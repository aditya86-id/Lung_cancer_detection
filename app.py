import os
import numpy as np
import openai
from flask import Flask, render_template, request, jsonify
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from werkzeug.utils import secure_filename
from scipy.special import softmax
import warnings

warnings.filterwarnings('ignore')

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
MODEL_PATH = 'best_model.hdf5'
IMAGE_SIZE = (350, 350)

# OpenAI Configuration
OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')  # Set this in environment variables
openai.api_key = OPENAI_API_KEY

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Class labels with detailed descriptions
CLASS_LABELS = {
    0: {
        'name': 'Adenocarcinoma',
        'description': 'A type of non-small cell lung cancer that starts in mucus-producing gland cells',
        'characteristics': 'Often found in the outer parts of the lungs, more common in non-smokers'
    },
    1: {
        'name': 'Large Cell Carcinoma',
        'description': 'A fast-growing type of non-small cell lung cancer',
        'characteristics': 'Can appear in any part of the lung, tends to grow and spread quickly'
    },
    2: {
        'name': 'Normal',
        'description': 'No signs of lung cancer detected',
        'characteristics': 'Healthy lung tissue with normal structure and appearance'
    },
    3: {
        'name': 'Squamous Cell Carcinoma',
        'description': 'A type of non-small cell lung cancer that starts in squamous cells',
        'characteristics': 'Usually found in the center of the lungs near the airways, strongly linked to smoking'
    }
}

# Load the model
model = None
try:
    model = load_model(MODEL_PATH)
    print("✅ Model loaded successfully!")
except Exception as e:
    print(f"⚠️  Could not load complete model: {e}")
    print("Attempting to load weights only...")
    try:
        import tensorflow as tf
        pretrained_model = tf.keras.applications.Xception(
            weights='imagenet', 
            include_top=False, 
            input_shape=[*IMAGE_SIZE, 3]
        )
        pretrained_model.trainable = False
        
        from tensorflow.keras.layers import GlobalAveragePooling2D, Dense
        from tensorflow.keras.models import Sequential
        
        model = Sequential()
        model.add(pretrained_model)
        model.add(GlobalAveragePooling2D())
        model.add(Dense(4, activation='softmax'))
        
        model.load_weights(MODEL_PATH)
        print("✅ Weights loaded successfully!")
    except Exception as e2:
        print(f"❌ Error loading weights: {e2}")
        model = None


def allowed_file(filename):
    """Check if the uploaded file is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def load_and_preprocess_image(img_path):
    """Load and preprocess image for prediction"""
    try:
        img = image.load_img(img_path, target_size=IMAGE_SIZE)
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array /= 255.0  # Normalize the image
        return img_array
    except Exception as e:
        print(f"Error preprocessing image: {e}")
        return None


def generate_openai_explanation(predicted_class, confidence, all_predictions):
    """Generate explanation using OpenAI API"""
    if not OPENAI_API_KEY:
        return "OpenAI API key not configured. Please set OPENAI_API_KEY environment variable."
    
    try:
        # Prepare the prediction details
        class_info = CLASS_LABELS[predicted_class]
        other_classes = []
        
        for idx, prob in enumerate(all_predictions):
            if idx != predicted_class:
                class_name = CLASS_LABELS[idx]['name']
                other_classes.append(f"{class_name}: {prob:.2f}%")
        
        # Create a detailed prompt
        prompt = f"""
        As a medical AI assistant, explain this lung cancer detection result:
        
        Predicted Class: {class_info['name']}
        Confidence: {confidence:.2f}%
        Class Description: {class_info['description']}
        
        Other class probabilities:
        {', '.join(other_classes)}
        
        Please provide:
        1. A simple explanation of what {class_info['name']} means in layman's terms
        2. Why the model might have predicted this (based on visual patterns it detects)
        3. What characteristics the model likely identified (if cancer type)
        4. Important notes about the confidence level and what users should do next
        5. A brief comparison with the other cancer types considered
        
        Keep the response professional but accessible to non-medical users.
        Use bullet points for clarity.
        Limit to 250 words.
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful medical AI assistant that explains lung cancer detection results in clear, understandable terms. Always emphasize that this is an AI prediction and recommend consulting healthcare professionals."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        print(f"OpenAI API Error: {e}")
        return "Could not generate explanation. Please check OpenAI API configuration."


def generate_fallback_explanation(predicted_class, confidence, all_predictions):
    """Generate a fallback explanation when OpenAI API is not available"""
    class_info = CLASS_LABELS[predicted_class]
    
    explanation = f"""
    ## {class_info['name']} - {confidence:.2f}% Confidence
    
    **What this means:**
    {class_info['description']}
    
    **Key Characteristics:**
    {class_info['characteristics']}
    
    **AI Model Analysis:**
    - The model analyzed visual patterns in your lung scan
    - It identified features consistent with {class_info['name'].lower() if class_info['name'] != 'Normal' else 'healthy lung tissue'}
    - The confidence level of {confidence:.2f}% indicates how certain the model is about this prediction
    
    **Other Considerations:**
    """
    
    for idx, prob in enumerate(all_predictions):
        if idx != predicted_class:
            class_name = CLASS_LABELS[idx]['name']
            explanation += f"- {class_name}: {prob:.2f}% probability\n"
    
    explanation += """
    
    **Important Note:**
    This is an AI-assisted prediction based on image analysis. It is not a medical diagnosis.
    Please consult with a qualified healthcare professional for proper diagnosis and treatment.
    """
    
    return explanation


@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    """Handle image upload and prediction"""
    
    # Check if model is loaded
    if model is None:
        return jsonify({
            'success': False,
            'error': 'Model not loaded. Please check if best_model.hdf5 exists.'
        }), 500
    
    # Check if file is in request
    if 'file' not in request.files:
        return jsonify({'success': False, 'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    # Check if file is selected
    if file.filename == '':
        return jsonify({'success': False, 'error': 'No file selected'}), 400
    
    # Check if file is allowed
    if not allowed_file(file.filename):
        return jsonify({
            'success': False,
            'error': 'Invalid file format. Allowed formats: png, jpg, jpeg, gif, bmp'
        }), 400
    
    try:
        # Save the uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Preprocess the image
        img_array = load_and_preprocess_image(filepath)
        if img_array is None:
            return jsonify({
                'success': False,
                'error': 'Error processing the image'
            }), 400
        
        # Make prediction
        predictions = model.predict(img_array, verbose=0)
        
        # Normalize predictions to probabilities using softmax
        probabilities = softmax(predictions[0])
        
        predicted_class_idx = int(np.argmax(probabilities))
        confidence = float(probabilities[predicted_class_idx]) * 100
        predicted_class_name = CLASS_LABELS[predicted_class_idx]['name']
        
        # Prepare all predictions
        all_predictions = {
            CLASS_LABELS[i]['name']: float(probabilities[i]) * 100
            for i in range(len(CLASS_LABELS))
        }
        
        # Generate explanation
        if OPENAI_API_KEY:
            explanation = generate_openai_explanation(
                predicted_class_idx, 
                confidence, 
                probabilities * 100
            )
        else:
            explanation = generate_fallback_explanation(
                predicted_class_idx,
                confidence,
                probabilities * 100
            )
        
        # Clean up uploaded file
        os.remove(filepath)
        
        return jsonify({
            'success': True,
            'predicted_class': predicted_class_name,
            'confidence': round(confidence, 2),
            'all_predictions': all_predictions,
            'explanation': explanation,
            'class_details': CLASS_LABELS[predicted_class_idx]
        })
    
    except Exception as e:
        print(f"Error during prediction: {e}")
        return jsonify({
            'success': False,
            'error': f'Error during prediction: {str(e)}'
        }), 500


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'openai_configured': bool(OPENAI_API_KEY)
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
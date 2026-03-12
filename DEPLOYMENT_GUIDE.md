# Lung Cancer Prediction - Deployment Guide

This guide will help you deploy and run the Lung Cancer Prediction web application locally or on a server.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- The pre-trained model file: `best_model.hdf5` (should be in the project root directory)

## Installation Steps

### 1. Clone/Download the Project

```bash
cd Lung-Cancer-Prediction-using-CNN-and-Transfer-Learning
```

### 2. Create a Virtual Environment (Recommended)

**On Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask: Web framework for the server
- TensorFlow: Deep learning framework
- Pillow: Image processing library
- NumPy: Numerical computing library
- Werkzeug: WSGI utilities

### 4. Verify Model File

Make sure the `best_model.hdf5` file is in the project root directory. If the model file is missing:

```
Project Root/
├── app.py
├── requirements.txt
├── best_model.hdf5  ← Should be here
├── templates/
│   └── index.html
└── dataset/
```

## Running the Application

### Local Development

```bash
python app.py
```

You should see output like:
```
 * Running on http://0.0.0.0:5000
 * Press CTRL+C to quit
```

Open your web browser and navigate to:
```
http://localhost:5000
```

### Using Gunicorn (Production)

For better performance in production, use Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

- `-w 4`: Use 4 worker processes
- `-b 0.0.0.0:5000`: Bind to all network interfaces on port 5000

## Using the Web Application

1. **Upload an Image**: Click the upload area or drag and drop an image
   - Supported formats: PNG, JPG, JPEG, GIF, BMP
   - Image will be resized to 350x350 pixels

2. **View Preview**: The uploaded image will display as a preview

3. **Make Prediction**: Click the "Predict" button to analyze the image

4. **View Results**: The results show:
   - Predicted cancer type
   - Confidence percentage
   - All prediction probabilities for each class

5. **Clear**: Click "Clear" to upload a new image

## API Endpoints

### Health Check
```
GET /health
```

Response:
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### Prediction
```
POST /predict
```

Request:
- Form data with key: `file`
- Value: Image file (PNG, JPG, JPEG, GIF, BMP)

Response (Success):
```json
{
  "success": true,
  "predicted_class": "Adenocarcinoma",
  "confidence": 85.5,
  "all_predictions": {
    "Adenocarcinoma": 0.855,
    "Large Cell Carcinoma": 0.082,
    "Normal": 0.042,
    "Squamous Cell Carcinoma": 0.021
  }
}
```

Response (Error):
```json
{
  "success": false,
  "error": "Error message here"
}
```

## Cancer Classes

The model can predict the following lung cancer types:

1. **Adenocarcinoma**: A type of non-small cell lung cancer that typically develops in the outer edges of the lungs
2. **Large Cell Carcinoma**: A less common type of lung cancer that grows quickly
3. **Normal**: Healthy lung tissue with no cancer detected
4. **Squamous Cell Carcinoma**: A type of lung cancer that typically starts in the cells lining the airways

## Deployment Options

### Option 1: Heroku (Free/Paid)

1. Install Heroku CLI
2. Create a `Procfile` in the project root:
   ```
   web: gunicorn app:app
   ```
3. Create a `.gitignore`:
   ```
   venv/
   __pycache__/
   *.pyc
   .DS_Store
   ```
4. Deploy:
   ```bash
   heroku login
   heroku create your-app-name
   git push heroku main
   ```

### Option 2: AWS (EC2)

1. Launch an EC2 instance with Ubuntu
2. SSH into the instance
3. Install Python and dependencies:
   ```bash
   sudo apt-get update
   sudo apt-get install python3-pip python3-venv
   ```
4. Clone the repository and install requirements
5. Use Gunicorn with Nginx as reverse proxy
6. Keep the application running with systemd or supervisor

### Option 3: Docker

Create a `Dockerfile`:

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

Build and run:
```bash
docker build -t lung-cancer-predictor .
docker run -p 5000:5000 lung-cancer-predictor
```

### Option 4: Google Cloud Run

1. Create a `cloudrun.yaml`:
   ```yaml
   runtime: python39
   entrypoint: gunicorn -w 4 -b 0.0.0.0:8080 app:app
   ```
2. Change `port=5000` to `port=8080` in `app.py`
3. Deploy using Google Cloud CLI

## Troubleshooting

### Model Not Loading
- Check if `best_model.hdf5` exists in the project root
- Verify the file size is correct (should be ~250+ MB)
- Try redownloading the model file

### Port Already in Use
```bash
# Find process using port 5000
lsof -i :5000

# Kill the process (get PID from above)
kill -9 <PID>
```

### TensorFlow/CUDA Issues
- If you have a GPU, install `tensorflow-gpu` instead
- On CPU-only systems, ensure you have enough RAM (minimum 2GB recommended)

### Memory Issues
- If the model fails to load, increase available memory
- Reduce number of Gunicorn workers: `gunicorn -w 2 ...`

### Image Upload Fails
- Check file size (maximum 16MB)
- Ensure file is a valid image format
- Try a different image format (JPG instead of PNG, etc.)

## Performance Tips

1. **Use GPU**: Install CUDA and cuDNN for faster predictions
2. **Increase Workers**: More Gunicorn workers = higher throughput (adjust based on CPU cores)
3. **Image Caching**: Consider caching frequently analyzed images
4. **Load Balancing**: Use multiple instances behind a load balancer for high traffic

## Testing the Deployment

```bash
# Test health endpoint
curl http://localhost:5000/health

# Test prediction with an image
curl -X POST -F "file=@path/to/image.jpg" http://localhost:5000/predict
```

## Security Considerations

1. **File Upload Limits**: Set `MAX_CONTENT_LENGTH` (currently 16MB)
2. **HTTPS**: Use HTTPS in production with Let's Encrypt
3. **CORS**: Add CORS headers if needed for cross-origin requests
4. **Authentication**: Add authentication if restricting access
5. **Input Validation**: All file types and sizes are validated

## Performance Metrics

- Average prediction time: 2-5 seconds
- Model size: ~250 MB
- RAM requirement: ~1-2 GB
- Recommended minimum CPU: 2 cores

## Support

For issues or improvements:
1. Check the main README.md
2. Review TensorFlow documentation: https://www.tensorflow.org/
3. Flask documentation: https://flask.palletsprojects.com/

## License

See the LICENSE file in the project root for licensing information.

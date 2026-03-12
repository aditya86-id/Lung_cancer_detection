# 🏗️ System Architecture

## Application Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    USER's WEB BROWSER                       │
│         ┌──────────────────────────────────────┐            │
│         │   Frontend (HTML/CSS/JavaScript)     │            │
│         │   ✓ Image Upload                     │            │
│         │   ✓ Drag & Drop                      │            │
│         │   ✓ Preview Display                  │            │
│         │   ✓ Results Display                  │            │
│         └──────────┬───────────────────────────┘            │
└────────────────────┼──────────────────────────────────────┘
                     │ HTTP/HTTPS
                     │ POST /predict
                     ↓
┌─────────────────────────────────────────────────────────────┐
│                    FLASK SERVER (app.py)                    │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Routes:                                              │   │
│  │  • GET  /           → Serve index.html             │   │
│  │  • POST /predict    → Handle predictions           │   │
│  │  • GET  /health     → Health check                 │   │
│  └──────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Request Processing:                                  │   │
│  │  1. Validate file (type, size)                      │   │
│  │  2. Save uploaded image                             │   │
│  │  3. Preprocess image (resize to 350x350)           │   │
│  │  4. Call model for prediction                       │   │
│  │  5. Format JSON response                            │   │
│  │  6. Delete temp file                                │   │
│  └──────────┬───────────────────────────────────────────┘   │
└─────────────┼──────────────────────────────────────────────┘
              │ Uses
              ↓
┌─────────────────────────────────────────────────────────────┐
│              TensorFlow/Keras Model                         │
│         (best_model.hdf5 - ~250 MB)                        │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Architecture: Xception (Transfer Learning)           │   │
│  │ • Input: 350x350 RGB image                          │   │
│  │ • Pre-trained: ImageNet weights                     │   │
│  │ • Output: 4 class probabilities                     │   │
│  │                                                      │   │
│  │ Classes:                                             │   │
│  │  0. Adenocarcinoma                                  │   │
│  │  1. Large Cell Carcinoma                            │   │
│  │  2. Normal                                          │   │
│  │  3. Squamous Cell Carcinoma                         │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Detailed Request Flow

```
1. USER UPLOADS IMAGE
   └─ Browser → POST /predict (multipart/form-data)

2. FLASK RECEIVES REQUEST
   ├─ Validate file format (PNG, JPG, etc.)
   ├─ Validate file size (< 16 MB)
   ├─ Save file to temp directory
   └─ Proceed to step 3

3. IMAGE PREPROCESSING
   ├─ Load image using Pillow
   ├─ Resize to 350x350 pixels
   ├─ Convert to numpy array
   ├─ Normalize (divide by 255)
   ├─ Add batch dimension
   └─ Proceed to step 4

4. PREDICT WITH MODEL
   ├─ Load best_model.hdf5 (if not cached)
   ├─ Run inference on preprocessed image
   ├─ Get 4 output probabilities
   ├─ Find class with highest probability
   └─ Proceed to step 5

5. FORMAT RESPONSE
   ├─ predicted_class: "Adenocarcinoma" (most likely)
   ├─ confidence: 92.5 (percentage)
   └─ all_predictions: { class: probability, ... }

6. CLEANUP & RETURN
   ├─ Delete temp uploaded file
   ├─ Return JSON response
   └─ Browser displays results

7. USER VIEWS RESULTS
   ├─ Predicted cancer type (big display)
   ├─ Confidence percentage
   ├─ Visual confidence bar
   └─ All predictions with probabilities
```

## System Components

### 1. Frontend (Browser)
```
templates/index.html
├─ HTML Structure
├─ CSS Styling (Responsive, Animated)
└─ JavaScript Logic
   ├─ File upload handling
   ├─ Drag & drop support
   ├─ Image preview
   ├─ API communication
   └─ Results display
```

### 2. Backend Server
```
app.py (Flask Application)
├─ Initialize Flask app
├─ Load TensorFlow model
├─ Define routes
│  ├─ / (serve HTML)
│  ├─ /predict (handle predictions)
│  └─ /health (status check)
├─ Image preprocessing functions
└─ Error handling
```

### 3. AI Model
```
best_model.hdf5 (Trained Neural Network)
├─ Base: Xception (ImageNet pre-trained)
├─ Input layer: 350x350 RGB images
├─ Hidden layers: Transfer learned features
└─ Output layer: 4 softmax neurons (probabilities)
```

### 4. Dependencies
```
requirements.txt
├─ Flask 3.0.0 (Web framework)
├─ TensorFlow 2.15.0 (Deep learning)
├─ Werkzeug 3.0.1 (WSGI utilities)
├─ Pillow 10.1.0 (Image processing)
└─ NumPy 1.24.3 (Numerical computing)
```

## Data Flow

### Incoming Image Path
```
User Computer
    ↓
Browser (index.html)
    ↓ [HTTP POST with image]
Flask Server (app.py)
    ↓
File Validation
    ↓
Pillow Library
    ↓
Image Resizing (→ 350x350)
    ↓
NumPy Array Processing
    ↓
TensorFlow Model
    ↓
Xception Network
    ↓ [4 probabilities]
Response Formatter
    ↓ [JSON response]
Browser Display
    ↓
User Sees Results
```

## Architecture Deployment Options

### Local Development
```
┌──────────────┐
│ Your Computer│
├──────────────┤
│ Python venv  │
├──────────────┤
│ Flask Server │ ← Python app.py
├──────────────┤
│ Port 5000    │
└──────────────┘
```

### Docker Local
```
┌──────────────────────┐
│ Your Computer        │
├──────────────────────┤
│ Docker Engine        │
├──────────────────────┤
│ ┌──────────────────┐ │
│ │ Container        │ │
│ ├──────────────────┤ │
│ │ Python Runtime   │ │
│ │ Flask Server     │ │
│ │ TensorFlow Model │ │
│ └──────────────────┘ │
│ Port 5000           │
└──────────────────────┘
```

### Cloud Deployment (Heroku/AWS/GCP)
```
┌─────────────────────────────┐
│ Cloud Provider              │
├─────────────────────────────┤
│ ┌─────────────────────────┐ │
│ │ Container / Instance    │ │
│ ├─────────────────────────┤ │
│ │ • Python                │ │
│ │ • Flask + Gunicorn      │ │
│ │ • TensorFlow Model      │ │
│ │ • Auto-scaling          │ │
│ └─────────────────────────┘ │
│ ┌─────────────────────────┐ │
│ │ Load Balancer           │ │
│ │ (for multiple instances)│ │
│ └─────────────────────────┘ │
│ ┌─────────────────────────┐ │
│ │ HTTPS / SSL Certificate │ │
│ └─────────────────────────┘ │
└─────────────────────────────┘
      ↓
   Users on Internet
```

## Performance Characteristics

### Timing Breakdown
```
Request Processing: 2-5 seconds per image
├─ File upload: 0-1s (depends on network)
├─ Model load (first time): 30s
├─ Model load (cached): 0s
├─ Preprocessing: 0.5-1s
├─ Inference: 1-3s
├─ Response formatting: <0.1s
└─ Network return: 0-1s
```

### Resource Usage
```
Memory:
├─ Flask server: ~100 MB
├─ Model loaded: ~500 MB
├─ Temporary files: ~5 MB (auto-cleaned)
└─ Total: ~1-2 GB recommended

CPU:
├─ Model inference: Single core (mostly)
├─ Multiple workers: Multi-core usage
└─ Recommended: 2+ cores

Storage:
├─ Application: ~50 MB
├─ Model: ~250 MB
├─ Uploads (temporary): 0 MB (auto-cleaned)
└─ Total: ~300 MB minimum
```

## Error Handling Flow

```
User Request
    ↓
┌─ File exists?
│  └─ No → Return error 400 "No file provided"
│
├─ File format valid?
│  └─ No → Return error 400 "Invalid format"
│
├─ File size OK?
│  └─ No → Return error 400 "File too large"
│
├─ Can preprocess image?
│  └─ No → Return error 400 "Error processing image"
│
├─ Can load model?
│  └─ No → Return error 500 "Model not loaded"
│
└─ Success
   └─ Return predictions JSON
```

## Security Architecture

```
Input Validation
├─ File type check
├─ File size limit (16 MB)
├─ Filename sanitization
└─ MIME type validation

Processing Safety
├─ Temporary file isolation
├─ Automatic cleanup
├─ Error isolation
└─ No data persistence

Network Security
├─ HTTPS (in production)
├─ No hardcoded secrets
├─ Secure headers
└─ CORS configured

File Handling
├─ Unique temp names
├─ Isolated upload folder
├─ Auto-delete after use
└─ No direct file access
```

## Scaling Architecture

### Single Instance
```
Browser → Gunicorn (1 worker) → Flask → TensorFlow Model
  Capacity: ~12 predictions/minute
  Latency: 2-5 seconds
```

### Multiple Workers (Same Machine)
```
Browser ↘
Browser →→ Gunicorn (4 workers) → Flask → TensorFlow Model
Browser ↗
  Capacity: ~48 predictions/minute (ideal)
  Latency: 2-5 seconds
```

### Load Balanced (Multiple Machines)
```
Browser ↘
Browser →→ Load Balancer ↘
Browser ↗              →→ Server 1 (TensorFlow)
                   ↗
             Server 2 (TensorFlow)
             Server 3 (TensorFlow)
  Capacity: Scales with number of servers
  Latency: 2-5 seconds (same)
```

---

This architecture provides:
- ✅ Simple, maintainable code structure
- ✅ Fast prediction response times
- ✅ Easy horizontal scaling
- ✅ Production-ready deployment
- ✅ Comprehensive error handling

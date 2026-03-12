# 🫁 Lung Cancer Prediction Web Application

A complete, production-ready web application for detecting lung cancer from medical images using deep learning (CNN with transfer learning).

## ✨ Features

- **Web-based Interface**: Beautiful, responsive UI for image upload and prediction
- **Real-time Predictions**: Get cancer classification in seconds
- **Multi-class Classification**: Detects 4 types of lung conditions:
  - Adenocarcinoma
  - Large Cell Carcinoma
  - Normal (Healthy)
  - Squamous Cell Carcinoma
- **Confidence Scores**: See prediction confidence and all classification probabilities
- **REST API**: Easy to integrate with other applications
- **Drag & Drop Upload**: User-friendly image upload with preview
- **Cross-platform**: Works on Windows, macOS, and Linux

## 🚀 Quick Start

### Fastest Way (Docker)
```bash
docker-compose up
```
Then open: **http://localhost:5000**

### Standard Setup (Python)

**On Linux/macOS:**
```bash
bash setup.sh
python app.py
```

**On Windows:**
```bash
setup.bat
python app.py
```

Then open: **http://localhost:5000**

See `QUICKSTART.md` for more details!

## 📋 Requirements

- Python 3.8+
- 2GB+ RAM (for model loading)
- 250MB disk space (for the model)
- Modern web browser

## 📁 Project Structure

```
Lung-Cancer-Prediction-using-CNN-and-Transfer-Learning/
├── app.py                      # Flask backend application
├── templates/
│   └── index.html             # Web interface frontend
├── best_model.hdf5            # Pre-trained neural network model
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Docker configuration
├── docker-compose.yml         # Docker Compose configuration
├── setup.sh                   # Linux/macOS setup script
├── run.sh                     # Linux/macOS run script
├── setup.bat                  # Windows setup script
├── run.bat                    # Windows run script
├── QUICKSTART.md              # Quick start guide
├── DEPLOYMENT_GUIDE.md        # Comprehensive deployment guide
└── dataset/                   # Training/testing dataset (optional)
```

## 🔧 Installation

### Option 1: Automatic Setup

**Linux/macOS:**
```bash
chmod +x setup.sh run.sh
bash setup.sh
```

**Windows:**
Double-click `setup.bat`

### Option 2: Manual Setup

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# Linux/macOS:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## ▶️ Running the Application

### Option 1: Quick Start Scripts

**Linux/macOS:**
```bash
bash run.sh
```

**Windows:**
Double-click `run.bat`

### Option 2: Manual Start

```bash
python app.py
```

### Option 3: Docker

```bash
docker-compose up
```

### Option 4: Production (Gunicorn)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

The application will be available at: **http://localhost:5000**

## 🖼️ How to Use

1. **Upload Image**
   - Click the upload area or drag & drop an image
   - Supported formats: PNG, JPG, JPEG, GIF, BMP
   - Maximum file size: 16 MB

2. **View Preview**
   - Image preview shows before prediction

3. **Get Prediction**
   - Click "🔍 Predict" button
   - Wait for analysis (2-5 seconds)

4. **View Results**
   - See predicted cancer type
   - Check confidence percentage
   - View all prediction probabilities

5. **Clear & Repeat**
   - Click "🔄 Clear" to upload a new image

## 🔌 API Usage

### Health Check
```bash
curl http://localhost:5000/health
```

Response:
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### Make Prediction
```bash
curl -X POST -F "file=@image.jpg" http://localhost:5000/predict
```

Response:
```json
{
  "success": true,
  "predicted_class": "Adenocarcinoma",
  "confidence": 92.5,
  "all_predictions": {
    "Adenocarcinoma": 0.925,
    "Large Cell Carcinoma": 0.045,
    "Normal": 0.020,
    "Squamous Cell Carcinoma": 0.010
  }
}
```

## 🚀 Deployment Options

### Local Development
- ✅ `python app.py` (see QUICKSTART.md)

### Docker (Local & Cloud)
- ✅ `docker-compose up` (local)
- ✅ Push to Docker Hub or cloud registry

### Heroku (Free tier available)
- See DEPLOYMENT_GUIDE.md for step-by-step instructions

### AWS EC2
- See DEPLOYMENT_GUIDE.md for step-by-step instructions

### Google Cloud Run
- See DEPLOYMENT_GUIDE.md for step-by-step instructions

### Custom Server (VPS)
- See DEPLOYMENT_GUIDE.md for Nginx + Gunicorn setup

For detailed deployment instructions, see **DEPLOYMENT_GUIDE.md**

## ⚙️ Configuration

Edit `app.py` to customize:

```python
# Image size for processing
IMAGE_SIZE = (350, 350)

# Maximum upload file size
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

# Flask debug mode
app.run(debug=True, host='0.0.0.0', port=5000)
```

## 📊 Model Information

- **Architecture**: Xception (pre-trained on ImageNet)
- **Input Size**: 350x350 RGB images
- **Output Classes**: 4 (Adenocarcinoma, Large Cell Carcinoma, Normal, Squamous Cell Carcinoma)
- **Accuracy**: Trained on comprehensive lung CT scan dataset
- **Model Size**: ~250 MB

## 🛠️ Troubleshooting

### Port Already in Use
```bash
# Linux/macOS
lsof -i :5000
kill -9 <PID>

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Model Not Loading
- Ensure `best_model.hdf5` exists in project root
- Check file size is correct (~250 MB)
- Verify sufficient disk space

### Memory Issues
- Close unnecessary applications
- Increase available RAM
- Use fewer Gunicorn workers

### Slow Predictions
- Consider using a GPU: `pip install tensorflow-gpu`
- Check CPU usage and available RAM
- Use production server (Gunicorn) instead of debug mode

### Python/Package Issues
```bash
# Upgrade pip
python -m pip install --upgrade pip

# Clear cache and reinstall
pip cache purge
pip install -r requirements.txt
```

See **DEPLOYMENT_GUIDE.md** for comprehensive troubleshooting.

## 🔒 Security

- ✅ File type validation
- ✅ File size limits (16 MB)
- ✅ Secure filename handling
- ✅ No sensitive data stored
- ✅ Uploaded files auto-deleted after prediction

For production deployment, add:
- HTTPS/SSL certificates
- Rate limiting
- Authentication/authorization
- CORS headers (if needed)

## 📈 Performance

- **Prediction Time**: 2-5 seconds per image
- **Throughput**: ~12 predictions/minute (single instance)
- **Concurrency**: Supports multiple simultaneous uploads
- **Resource Usage**: 1-2 GB RAM, 2+ CPU cores recommended

## 🧪 Testing

### Test the API
```bash
# Health check
curl http://localhost:5000/health

# Make prediction (replace path/to/image.jpg)
curl -X POST -F "file=@path/to/image.jpg" http://localhost:5000/predict
```

### Test with Web Browser
1. Open http://localhost:5000
2. Upload a test image
3. Click Predict
4. View results

## 📚 Additional Resources

- **Quick Start**: See `QUICKSTART.md`
- **Deployment Guide**: See `DEPLOYMENT_GUIDE.md`
- **Original Project**: See `README.md`
- **Model Training**: See `Lung Cancer Pred.ipynb` (Jupyter notebook)

## 🤝 Contributing

To improve this project:
1. Test with diverse lung images
2. Report issues and bugs
3. Suggest UI/UX improvements
4. Optimize model performance

## ⚖️ License

This project is provided as-is for educational and medical research purposes. See LICENSE file for details.

## ⚠️ Medical Disclaimer

**IMPORTANT**: This application is for demonstration and research purposes only. It should NOT be used for actual medical diagnosis. Always consult qualified medical professionals for lung cancer diagnosis and treatment.

---

## 📞 Getting Help

1. **Quick Setup Issues**: See `QUICKSTART.md`
2. **Deployment Help**: See `DEPLOYMENT_GUIDE.md`
3. **API Questions**: Check API section above
4. **Model Info**: See original `README.md`

---

**Ready to start? Run: `docker-compose up` or `bash setup.sh && python app.py`**

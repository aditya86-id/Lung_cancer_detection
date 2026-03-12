# Quick Start Guide

Get the Lung Cancer Prediction web application running in minutes!

## ⚡ 30-Second Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open in Browser
Navigate to: **http://localhost:5000**

That's it! 🎉

---

## 🐳 Using Docker (Recommended)

### One-Command Setup
```bash
docker-compose up
```

The application will be available at: **http://localhost:5000**

To stop: Press `Ctrl+C` or run `docker-compose down`

---

## 📱 Using the Application

1. **Click or drag** an image onto the upload area
2. Click **"🔍 Predict"** button
3. View the prediction results instantly

### Supported Image Formats
- PNG, JPG, JPEG, GIF, BMP

### Image Requirements
- Preferably lung CT scans or X-rays
- Maximum file size: 16 MB
- Recommended size: 350x350 pixels

---

## 🔧 Environment Setup (Linux/macOS)

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

---

## 🔧 Environment Setup (Windows)

```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

---

## 📊 API Usage

### Test the API with curl

**Health Check:**
```bash
curl http://localhost:5000/health
```

**Make a Prediction:**
```bash
curl -X POST -F "file=@path/to/image.jpg" http://localhost:5000/predict
```

---

## ❓ Troubleshooting

### "Model not found" Error
- Ensure `best_model.hdf5` is in the project root directory
- Check file size (~250+ MB)

### Port 5000 Already in Use
```bash
# Linux/macOS - Kill process on port 5000
lsof -i :5000
kill -9 <PID>

# Or use a different port by modifying app.py line ~117:
# app.run(debug=True, host='0.0.0.0', port=5001)
```

### TensorFlow Not Installing
```bash
# Try installing specific version
pip install tensorflow==2.15.0
```

### Memory Issues
- Close other applications
- If using Docker, allocate more memory in docker-compose.yml

---

## 📚 Learn More

- Full guide: See `DEPLOYMENT_GUIDE.md`
- Project details: See `README.md`

---

## 🚀 Ready for Production?

See `DEPLOYMENT_GUIDE.md` for options on:
- Heroku deployment
- AWS EC2 deployment
- Google Cloud Run
- Docker production setup

---

**Questions? Check DEPLOYMENT_GUIDE.md or the main README.md**

#!/bin/bash

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}============================================${NC}"
echo -e "${BLUE}Lung Cancer Prediction - Setup Script${NC}"
echo -e "${BLUE}============================================${NC}"
echo ""

# Check Python installation
echo -e "${YELLOW}[1/4] Checking Python installation...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}✗ Python3 is not installed. Please install Python 3.8 or higher.${NC}"
    exit 1
fi
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo -e "${GREEN}✓ Python $PYTHON_VERSION found${NC}"
echo ""

# Create virtual environment
echo -e "${YELLOW}[2/4] Setting up virtual environment...${NC}"
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}✓ Virtual environment created${NC}"
else
    echo -e "${GREEN}✓ Virtual environment already exists${NC}"
fi
source venv/bin/activate
echo ""

# Install requirements
echo -e "${YELLOW}[3/4] Installing dependencies...${NC}"
pip install --quiet --upgrade pip setuptools wheel
pip install --quiet -r requirements.txt
echo -e "${GREEN}✓ Dependencies installed${NC}"
echo ""

# Check model file
echo -e "${YELLOW}[4/4] Verifying model file...${NC}"
if [ ! -f "best_model.hdf5" ]; then
    echo -e "${RED}✗ Model file 'best_model.hdf5' not found!${NC}"
    echo -e "${YELLOW}  Please ensure the model file is in the project root directory.${NC}"
    exit 1
fi
MODEL_SIZE=$(du -h best_model.hdf5 | cut -f1)
echo -e "${GREEN}✓ Model file found (Size: $MODEL_SIZE)${NC}"
echo ""

echo -e "${BLUE}============================================${NC}"
echo -e "${GREEN}✓ Setup completed successfully!${NC}"
echo -e "${BLUE}============================================${NC}"
echo ""
echo -e "${YELLOW}To start the application, run:${NC}"
echo -e "${GREEN}  python app.py${NC}"
echo ""
echo -e "${YELLOW}The web interface will be available at:${NC}"
echo -e "${GREEN}  http://localhost:5000${NC}"
echo ""
echo -e "${YELLOW}To deactivate the virtual environment, run:${NC}"
echo -e "${GREEN}  deactivate${NC}"
echo ""

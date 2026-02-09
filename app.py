"""
🌐 LLFormer Web Interface - Complete Paper Results
Hugging Face Spaces Deployment
"""

import streamlit as st
import torch
import cv2
import numpy as np
import os
from glob import glob
from natsort import natsorted
from PIL import Image
import torchvision.transforms.functional as TF
from model.LLFormer import LLFormer
import time
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')

# Import webapp content
import sys
sys.path.insert(0, '.')

# Hugging Face specific setup
def setup_huggingface_space():
    """Setup for Hugging Face Spaces with demo images"""
    model_path = "checkpoints/LOL/models/model_bestPSNR.pth"
    
    # Check if model exists
    if not os.path.exists(model_path):
        st.error("⚠️ Model file not found!")
        st.info("""
        **Setup Instructions:**
        1. Upload `model_bestPSNR.pth` (282 MB) to `checkpoints/LOL/models/` folder in Files tab
        2. Upload sample images to `datasets/LOL/test/low/` and `datasets/LOL/test/high/`
        3. Refresh this page
        """)
        st.stop()

# Run setup check
setup_huggingface_space()

# Import and run main webapp
exec(open('webapp.py').read())

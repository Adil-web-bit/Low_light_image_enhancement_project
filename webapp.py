"""
🌐 LLFormer Web Interface - Complete Paper Results
Shows ALL metrics for every enhancement!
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

# Cloud deployment setup
def check_and_setup_cloud():
    """Check if model and dataset exist, download if needed"""
    model_path = "checkpoints/LOL/models/model_bestPSNR.pth"
    
    if not os.path.exists(model_path):
        st.warning("⚠️ First time setup - Downloading model and dataset...")
        try:
            import setup_cloud
            setup_cloud.setup_directories()
            setup_cloud.download_pretrained_model()
            st.success("✅ Setup complete! Please refresh the page.")
            st.stop()
        except Exception as e:
            st.error(f"❌ Setup failed: {e}")
            st.info("Please check setup_cloud.py for Google Drive links")
            st.stop()

# Run cloud setup check
check_and_setup_cloud()

# Page config
st.set_page_config(
    page_title="LLFormer - Low-Light Enhancement",
    page_icon="🌟",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {background-color: #0e1117;}
    .stButton>button {
        background-color: #00cc00;
        color: white;
        font-size: 18px;
        padding: 10px 24px;
        border-radius: 8px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #00ff00;
    }
    h1 {color: #00ff00;}
    h2 {color: #00cc00;}
    h3 {color: #00aa00;}
    </style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    """Load pretrained model (cached)"""
    device = 'cpu'
    weights_path = './checkpoints/LOL/models/model_bestPSNR.pth'
    
    model = LLFormer(
        inp_channels=3, out_channels=3, dim=16,
        num_blocks=[2,4,8,16], num_refinement_blocks=2,
        heads=[1,2,4,8], ffn_expansion_factor=2.66,
        bias=False, LayerNorm_type='WithBias',
        attention=True, skip=False
    )
    
    checkpoint = torch.load(weights_path, map_location=device)
    if 'state_dict' in checkpoint:
        model.load_state_dict(checkpoint['state_dict'])
    else:
        model.load_state_dict(checkpoint)
    
    model.to(device)
    model.eval()
    return model, device

def enhance_image(model, img_pil, device):
    """Enhance image"""
    # Resize to compatible size
    h, w = img_pil.height, img_pil.width
    new_h = ((h // 16) * 16) if h > 16 else 16
    new_w = ((w // 16) * 16) if w > 16 else 16
    
    if (h, w) != (new_h, new_w):
        img_pil = img_pil.resize((new_w, new_h), Image.BICUBIC)
    
    # Convert to tensor
    input_tensor = TF.to_tensor(img_pil).unsqueeze(0).to(device)
    
    # Enhance
    with torch.no_grad():
        enhanced = model(input_tensor)
    
    # Convert back
    enhanced = enhanced.squeeze(0).cpu().numpy()
    enhanced = np.transpose(enhanced, (1, 2, 0))
    enhanced = np.clip(enhanced * 255, 0, 255).astype(np.uint8)
    
    # Resize back
    if (new_h, new_w) != (h, w):
        enhanced = cv2.resize(enhanced, (w, h), interpolation=cv2.INTER_CUBIC)
    
    return Image.fromarray(enhanced)

def calculate_metrics(img1_np, img2_np):
    """Calculate PSNR and SSIM"""
    psnr_val = psnr(img1_np, img2_np, data_range=255)
    ssim_val = ssim(img1_np, img2_np, multichannel=True, channel_axis=2, data_range=255)
    return psnr_val, ssim_val

def calculate_all_metrics(input_img, enhanced_img, ground_truth=None):
    """Calculate ALL paper metrics including noise reduction"""
    input_np = np.array(input_img)
    enhanced_np = np.array(enhanced_img)
    
    metrics = {}
    
    # Basic info
    metrics['input_size'] = f"{input_img.width}x{input_img.height}"
    metrics['channels'] = input_np.shape[2] if len(input_np.shape) == 3 else 1
    
    # Brightness metrics
    metrics['input_brightness'] = np.mean(input_np)
    metrics['enhanced_brightness'] = np.mean(enhanced_np)
    metrics['brightness_improvement'] = metrics['enhanced_brightness'] - metrics['input_brightness']
    metrics['brightness_gain_percent'] = (metrics['brightness_improvement'] / metrics['input_brightness'] * 100)
    
    # Contrast
    metrics['input_contrast'] = np.std(input_np)
    metrics['enhanced_contrast'] = np.std(enhanced_np)
    metrics['contrast_improvement'] = metrics['enhanced_contrast'] - metrics['input_contrast']
    
    # Noise estimation (via Laplacian variance)
    input_gray = cv2.cvtColor(input_np, cv2.COLOR_RGB2GRAY)
    enhanced_gray = cv2.cvtColor(enhanced_np, cv2.COLOR_RGB2GRAY)
    metrics['input_noise'] = cv2.Laplacian(input_gray, cv2.CV_64F).var()
    metrics['enhanced_noise'] = cv2.Laplacian(enhanced_gray, cv2.CV_64F).var()
    metrics['noise_reduction'] = ((metrics['input_noise'] - metrics['enhanced_noise']) / metrics['input_noise'] * 100) if metrics['input_noise'] > 0 else 0
    
    # If ground truth available
    if ground_truth is not None:
        gt_np = np.array(ground_truth)
        if gt_np.shape != enhanced_np.shape:
            gt_np = cv2.resize(gt_np, (enhanced_np.shape[1], enhanced_np.shape[0]))
        
        # PSNR & SSIM vs ground truth
        metrics['psnr'] = psnr(gt_np, enhanced_np, data_range=255)
        metrics['ssim'] = ssim(gt_np, enhanced_np, multichannel=True, channel_axis=2, data_range=255)
        metrics['mse'] = np.mean((gt_np.astype(float) - enhanced_np.astype(float)) ** 2)
        metrics['has_ground_truth'] = True
    else:
        # Self-reference metrics (vs input)
        metrics['psnr'] = psnr(input_np, enhanced_np, data_range=255)
        metrics['ssim'] = ssim(input_np, enhanced_np, multichannel=True, channel_axis=2, data_range=255)
        metrics['has_ground_truth'] = False
    
    return metrics

def display_complete_results(input_img, enhanced_img, metrics, process_time, ground_truth=None, img_name="image"):
    """Display ALL paper-ready results"""
    
    st.markdown("---")
    st.markdown("## 📊 COMPLETE ENHANCEMENT RESULTS FOR PAPER")
    
    # === Ground Truth Warning ===
    if not metrics['has_ground_truth']:
        st.warning("""
        ⚠️ **No Ground Truth Available** - PSNR/SSIM calculated vs input image (not accurate for paper!)
        
        **For paper publication:** Use LOL dataset images (have ground truth) for quantitative metrics.  
        **This image:** Use for qualitative/visual analysis only (before/after comparison).
        """)
    else:
        st.success("""
        ✅ **Ground Truth Available** - PSNR/SSIM calculated vs professional reference (accurate for paper!)
        
        **These metrics are publication-ready!** Use them in your paper's quantitative results section.
        """)
    
    # === Metrics Overview ===
    st.markdown("### 📈 KEY QUANTITATIVE METRICS")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("#### ⚡ Performance")
        st.metric("Processing Time", f"{process_time:.2f}s")
        st.metric("Image Size", metrics['input_size'])
    
    with col2:
        st.markdown("#### 🎯 Quality Metrics")
        if metrics['has_ground_truth']:
            # With ground truth - reliable metrics
            if 'psnr' in metrics:
                st.metric("PSNR (vs GT)", f"{metrics['psnr']:.2f} dB", 
                         delta="✅ Paper-ready", delta_color="normal")
            if 'ssim' in metrics:
                st.metric("SSIM (vs GT)", f"{metrics['ssim']:.4f}",
                         delta="✅ Accurate", delta_color="normal")
        else:
            # Without ground truth - unreliable
            if 'psnr' in metrics:
                st.metric("PSNR (vs Input)", f"{metrics['psnr']:.2f} dB", 
                         delta="⚠️ Not accurate", delta_color="off")
            if 'ssim' in metrics:
                st.metric("SSIM (vs Input)", f"{metrics['ssim']:.4f}",
                         delta="⚠️ Unreliable", delta_color="off")
    
    with col3:
        st.markdown("#### ✨ Enhancement")
        st.metric("Brightness Gain", f"+{metrics['brightness_improvement']:.1f}",
                 delta=f"{metrics['brightness_gain_percent']:.1f}% ✅", delta_color="normal")
        st.metric("Contrast Gain", f"+{metrics['contrast_improvement']:.1f}",
                 delta="✅ Reliable", delta_color="normal")
    
    with col4:
        st.markdown("#### 📊 Visual Quality")
        if metrics['has_ground_truth']:
            st.metric("Status", "Publication Ready", delta="✅ Use in paper")
        else:
            st.metric("Status", "Visual Demo", delta="⚠️ Qualitative only")
        st.metric("Processing", f"{process_time:.2f}s")
    
    # === Detailed Metrics Table ===
    st.markdown("---")
    if metrics['has_ground_truth']:
        st.markdown("### 📋 ✅ PAPER-READY METRICS TABLE (WITH GROUND TRUTH)")
    else:
        st.markdown("### 📋 ⚠️ QUALITATIVE METRICS ONLY (NO GROUND TRUTH)")
        st.info("💡 **For paper publication:** These PSNR/SSIM values are calculated vs input (unreliable). Use LOL dataset images for accurate quantitative results. This image is good for visual comparison only.")
    
    results_table = f"""
| Metric | Value | Description | Paper Status |
|--------|-------|-------------|--------------|
| **Image Name** | {img_name} | Input file | - |
| **Resolution** | {metrics['input_size']} | {metrics['channels']} color channels | ✅ |
| **Processing Time** | {process_time:.2f}s | CPU inference time | ✅ |"""
    
    if metrics['has_ground_truth']:
        results_table += f"""
| **PSNR** | **{metrics['psnr']:.2f} dB** | Peak SNR (vs Ground Truth) | ✅ **Use in paper** |
| **SSIM** | **{metrics['ssim']:.4f}** | Structural Similarity (vs GT) | ✅ **Use in paper** |"""
    else:
        results_table += f"""
| **PSNR** | ~~{metrics['psnr']:.2f} dB~~ | Peak SNR (vs Input - unreliable) | ⚠️ **Don't use** |
| **SSIM** | ~~{metrics['ssim']:.4f}~~ | Similarity (vs Input - unreliable) | ⚠️ **Don't use** |"""
    
    if 'mse' in metrics:
        results_table += f"\n| **MSE** | {metrics['mse']:.2f} | Mean Squared Error | ✅ **Use in paper** |"
    
    results_table += f"""
| **Input Brightness** | {metrics['input_brightness']:.2f} | Mean pixel value | ✅ |
| **Enhanced Brightness** | {metrics['enhanced_brightness']:.2f} | Mean pixel value | ✅ |
| **Brightness Improvement** | +{metrics['brightness_improvement']:.2f} | {metrics['brightness_gain_percent']:.1f}% increase | ✅ **Use in paper** |
| **Input Contrast** | {metrics['input_contrast']:.2f} | Standard deviation | ✅ |
| **Enhanced Contrast** | {metrics['enhanced_contrast']:.2f} | Standard deviation | ✅ |
| **Contrast Improvement** | +{metrics['contrast_improvement']:.2f} | Std dev increase | ✅ **Use in paper** |
"""
    
    st.markdown(results_table)
    
    # === Visual Comparisons ===
    st.markdown("---")
    st.markdown("### 🖼️ VISUAL COMPARISON")
    
    if ground_truth:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("#### 🌑 Input (Dark)")
            st.image(input_img, use_container_width=True)
        with col2:
            st.markdown("#### 🌟 Enhanced (LLFormer)")
            st.image(enhanced_img, use_container_width=True)
        with col3:
            st.markdown("#### ✅ Ground Truth")
            st.image(ground_truth, use_container_width=True)
    else:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### 🌑 BEFORE (Dark Input)")
            st.image(input_img, use_container_width=True)
        with col2:
            st.markdown("#### 🌟 AFTER (Enhanced)")
            st.image(enhanced_img, use_container_width=True)
    
    # === Histograms ===
    st.markdown("---")
    st.markdown("### 📊 BRIGHTNESS DISTRIBUTION ANALYSIS")
    
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    
    # Input histogram
    input_np = np.array(input_img)
    axes[0].hist(input_np.flatten(), bins=50, color='red', alpha=0.7, label='Input')
    axes[0].set_title('Input Image Histogram', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Pixel Intensity')
    axes[0].set_ylabel('Frequency')
    axes[0].axvline(metrics['input_brightness'], color='blue', linestyle='--', label=f'Mean: {metrics["input_brightness"]:.1f}')
    axes[0].legend()
    axes[0].grid(alpha=0.3)
    
    # Enhanced histogram
    enhanced_np = np.array(enhanced_img)
    axes[1].hist(enhanced_np.flatten(), bins=50, color='green', alpha=0.7, label='Enhanced')
    axes[1].set_title('Enhanced Image Histogram', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Pixel Intensity')
    axes[1].set_ylabel('Frequency')
    axes[1].axvline(metrics['enhanced_brightness'], color='blue', linestyle='--', label=f'Mean: {metrics["enhanced_brightness"]:.1f}')
    axes[1].legend()
    axes[1].grid(alpha=0.3)
    
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    
    # === Side-by-Side ===
    st.markdown("---")
    st.markdown("### 🔍 SIDE-BY-SIDE COMPARISON (FOR PAPER FIGURE)")
    comparison = np.hstack([input_np, enhanced_np])
    st.image(comparison, caption="Left: Input | Right: Enhanced", use_container_width=True)
    
    # === Download Options ===
    st.markdown("---")
    st.markdown("### 💾 DOWNLOAD RESULTS FOR PAPER")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Enhanced image
        enhanced_bgr = cv2.cvtColor(enhanced_np, cv2.COLOR_RGB2BGR)
        _, buffer1 = cv2.imencode('.png', enhanced_bgr)
        st.download_button(
            "📥 Enhanced Image",
            data=buffer1.tobytes(),
            file_name=f"enhanced_{img_name}",
            mime="image/png",
            use_container_width=True
        )
    
    with col2:
        # Comparison
        comparison_bgr = cv2.cvtColor(comparison, cv2.COLOR_RGB2BGR)
        _, buffer2 = cv2.imencode('.png', comparison_bgr)
        st.download_button(
            "📥 Comparison Image",
            data=buffer2.tobytes(),
            file_name=f"comparison_{img_name}",
            mime="image/png",
            use_container_width=True
        )
    
    with col3:
        # Metrics as text
        metrics_text = results_table
        st.download_button(
            "📥 Metrics (Markdown)",
            data=metrics_text,
            file_name=f"metrics_{img_name}.md",
            mime="text/markdown",
            use_container_width=True
        )

# Title
st.title("🌟 LLFormer - Complete Paper Results")
st.markdown("### LOL Dataset Enhancement with Paper-Ready Metrics")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("📂 Image Source")
    
    # Mode selection
    mode = st.radio(
        "Select LOL Dataset:",
        ["📁 LOL Test (15 images)", 
         "📚 LOL Train (485 images)"]
    )
    
    st.markdown("---")
    st.markdown("### 📊 Model Info")
    st.success("**Model:** LLFormer  \n**PSNR:** 23.52 dB  \n**SSIM:** 0.8145  \n**Status:** ✅ Ready")
    
    st.markdown("---")
    st.info("💡 **Paper-Ready Results:** All images have ground truth for accurate PSNR/SSIM metrics!")

# Load model
try:
    with st.spinner("Loading model..."):
        model, device = load_model()
    st.success("✅ Model loaded successfully!")
except Exception as e:
    st.error(f"❌ Error loading model: {e}")
    st.stop()

# Main content
if mode == "📁 LOL Test (15 images)":
    st.header("📁 LOL Test Dataset - 15 Images (Standard Benchmark)")
    st.info("✅ **Official test set** - Use these results in your paper's main quantitative section!")
    
    # Get LOL dataset images
    low_dir = './datasets/LOL/test/low'
    high_dir = './datasets/LOL/test/high'
    
    if not os.path.exists(low_dir):
        st.error(f"❌ Dataset not found at {low_dir}")
        st.stop()
    
    low_images = natsorted(glob(os.path.join(low_dir, '*.png')))
    
    if len(low_images) == 0:
        st.warning("No images found in dataset!")
        st.stop()
    
    # Show available images list
    st.info(f"📁 **{len(low_images)} images available with ground truth:**  \n" + ", ".join([os.path.basename(p) for p in low_images[:15]]))
    
    # Image selection with thumbnails
    st.markdown("### Choose an image:")
    
    # Create columns for thumbnails
    cols = st.columns(5)
    selected_idx = None
    
    for idx, img_path in enumerate(low_images):
        col = cols[idx % 5]
        with col:
            img_name = os.path.basename(img_path)
            img = Image.open(img_path)
            st.image(img, caption=img_name, use_container_width=True)
            if st.button(f"Select", key=f"select_{idx}"):
                selected_idx = idx
    
    # Or dropdown selection
    st.markdown("### Or select from dropdown:")
    image_names = [os.path.basename(p) for p in low_images]
    selected_name = st.selectbox("Choose image:", image_names)
    selected_idx = image_names.index(selected_name)
    
    if selected_idx is not None:
        low_path = low_images[selected_idx]
        high_path = os.path.join(high_dir, os.path.basename(low_path))
        
        st.markdown("---")
        st.header(f"🎨 Processing: {os.path.basename(low_path)}")
        
        # Load images
        low_img = Image.open(low_path).convert('RGB')
        gt_img = None
        if os.path.exists(high_path):
            gt_img = Image.open(high_path).convert('RGB')
            st.success(f"✅ Ground truth available! Will compare with reference image for accurate PSNR/SSIM.")
        else:
            st.error(f"❌ WARNING: No ground truth found for {os.path.basename(low_path)}! Metrics will be inaccurate.")
        
        # Show input
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image(low_img, caption="Input Image", use_container_width=True)
        
        # Enhance button
        if st.button("✨ ENHANCE & GET COMPLETE RESULTS", key="enhance_btn", type="primary", use_container_width=True):
            with st.spinner("🔄 Enhancing and calculating all metrics..."):
                start_time = time.time()
                enhanced_img = enhance_image(model, low_img, device)
                process_time = time.time() - start_time
                
                # Calculate ALL metrics
                metrics = calculate_all_metrics(low_img, enhanced_img, gt_img)
            
            st.balloons()
            st.success(f"✅ Enhancement complete in {process_time:.2f}s!")
            
            # Display COMPLETE results
            display_complete_results(
                low_img, 
                enhanced_img, 
                metrics, 
                process_time, 
                gt_img, 
                os.path.basename(low_path)
            )

elif mode == "📚 LOL Train (485 images)":
    st.header("📚 LOL Train Dataset - 485 Images (Additional Validation)")
    st.info("✅ **Training set with ground truth** - Use for additional validation & robustness analysis!")
    
    # Get LOL train dataset images
    low_dir = './datasets/LOL/train/low'
    high_dir = './datasets/LOL/train/high'
    
    if not os.path.exists(low_dir):
        st.error(f"❌ Train dataset not found at {low_dir}")
        st.stop()
    
    low_images = natsorted(glob(os.path.join(low_dir, '*.png')))
    
    if len(low_images) == 0:
        st.warning("No images found in train dataset!")
        st.stop()
    
    st.markdown(f"### 🎯 {len(low_images)} Training Images Available")
    st.markdown("**Choose from dropdown below** (too many to show thumbnails!)")
    
    # Dropdown selection only (485 images too many for thumbnails)
    image_names = [os.path.basename(p) for p in low_images]
    selected_name = st.selectbox("Choose training image:", image_names, help="Select any of 485 images")
    
    if selected_name:
        low_path = os.path.join(low_dir, selected_name)
        high_path = os.path.join(high_dir, selected_name)
        
        st.markdown("---")
        st.header(f"🎨 Processing: {selected_name}")
        
        # Load images
        low_img = Image.open(low_path).convert('RGB')
        gt_img = None
        if os.path.exists(high_path):
            gt_img = Image.open(high_path).convert('RGB')
        else:
            st.warning(f"⚠️ Ground truth not found for {selected_name}")
        
        # Show input
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image(low_img, caption="Input Image", use_container_width=True)
        
        # Enhance button
        if st.button("✨ ENHANCE & GET COMPLETE RESULTS", key="enhance_train", type="primary", use_container_width=True):
            with st.spinner("🔄 Enhancing and calculating all metrics..."):
                start_time = time.time()
                enhanced_img = enhance_image(model, low_img, device)
                process_time = time.time() - start_time
                
                # Calculate ALL metrics
                metrics = calculate_all_metrics(low_img, enhanced_img, gt_img)
            
            st.balloons()
            st.success(f"✅ Enhancement complete in {process_time:.2f}s!")
            
            # Display COMPLETE results
            display_complete_results(
                low_img, 
                enhanced_img, 
                metrics, 
                process_time, 
                gt_img, 
                selected_name
            )

else:
    st.info("👈 Select an image from LOL Test or LOL Train to begin")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>🌟 <b>LLFormer</b> - Ultra-High-Definition Low-Light Image Enhancement</p>
        <p>Wang et al., AAAI 2023 | 24.5M Parameters | PSNR: 23.52 dB</p>
    </div>
""", unsafe_allow_html=True)


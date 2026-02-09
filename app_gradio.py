"""
🌟 LLFormer - Low-Light Image Enhancement
Gradio Demo for Hugging Face Spaces
"""

import gradio as gr
import torch
import cv2
import numpy as np
import os
from PIL import Image
import torchvision.transforms.functional as TF
from model.LLFormer import LLFormer
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim
from glob import glob
from natsort import natsorted

# Load model
@torch.no_grad()
def load_model():
    """Load pretrained LLFormer model"""
    model_path = "checkpoints/LOL/models/model_bestPSNR.pth"
    
    if not os.path.exists(model_path):
        return None
    
    model = LLFormer()
    checkpoint = torch.load(model_path, map_location='cpu')
    model.load_state_dict(checkpoint['state_dict'])
    model.eval()
    return model

# Initialize model
print("Loading model...")
model = load_model()
device = torch.device('cpu')

if model is not None:
    model = model.to(device)
    print("✅ Model loaded successfully!")
else:
    print("⚠️ Model file not found - upload model_bestPSNR.pth to checkpoints/LOL/models/")

def enhance_image(input_img):
    """Enhance low-light image"""
    if model is None:
        return None, "❌ Model not loaded. Please upload model file."
    
    # Convert to tensor
    img = np.array(input_img).astype(np.float32) / 255.0
    
    # Resize to multiple of 16
    h, w = img.shape[:2]
    new_h = (h // 16) * 16 if h % 16 != 0 else h
    new_w = (w // 16) * 16 if w % 16 != 0 else w
    
    if new_h != h or new_w != w:
        img = cv2.resize(img, (new_w, new_h))
    
    # To tensor
    input_tensor = TF.to_tensor(img).unsqueeze(0).to(device)
    
    # Enhance
    with torch.no_grad():
        enhanced_tensor = model(input_tensor)
    
    # Back to image
    enhanced_img = enhanced_tensor.squeeze(0).cpu().permute(1, 2, 0).numpy()
    enhanced_img = np.clip(enhanced_img * 255, 0, 255).astype(np.uint8)
    
    # Resize back to original if needed
    if new_h != h or new_w != w:
        enhanced_img = cv2.resize(enhanced_img, (w, h))
    
    return enhanced_img

def calculate_metrics(input_img, enhanced_img, gt_img=None):
    """Calculate all metrics"""
    metrics = {}
    
    # Convert to numpy arrays
    input_np = np.array(input_img).astype(np.float32)
    enhanced_np = np.array(enhanced_img).astype(np.float32)
    
    # Brightness improvement
    input_brightness = np.mean(input_np)
    enhanced_brightness = np.mean(enhanced_np)
    brightness_gain = ((enhanced_brightness - input_brightness) / input_brightness) * 100
    
    metrics['Input Brightness'] = f"{input_brightness:.2f}"
    metrics['Enhanced Brightness'] = f"{enhanced_brightness:.2f}"
    metrics['Brightness Gain'] = f"{brightness_gain:.2f}%"
    
    # If ground truth available
    if gt_img is not None:
        gt_np = np.array(gt_img).astype(np.float32)
        
        # PSNR and SSIM vs ground truth
        psnr_value = psnr(gt_np / 255.0, enhanced_np / 255.0, data_range=1.0)
        ssim_value = ssim(gt_np / 255.0, enhanced_np / 255.0, 
                         data_range=1.0, channel_axis=2)
        
        metrics['PSNR (vs GT)'] = f"{psnr_value:.2f} dB ✅"
        metrics['SSIM (vs GT)'] = f"{ssim_value:.4f} ✅"
    else:
        metrics['PSNR'] = "N/A (no ground truth)"
        metrics['SSIM'] = "N/A (no ground truth)"
    
    # Format as markdown table
    markdown = "## 📊 Enhancement Metrics\n\n"
    markdown += "| Metric | Value |\n"
    markdown += "|--------|-------|\n"
    for key, value in metrics.items():
        markdown += f"| {key} | {value} |\n"
    
    return markdown

def process_image(input_image, dataset_choice=None, image_name=None):
    """Process image - either uploaded or from dataset"""
    
    if input_image is None and (dataset_choice is None or image_name is None):
        return None, None, "⚠️ Please upload an image or select from dataset"
    
    # Load from dataset if selected
    gt_img = None
    if dataset_choice and image_name:
        low_path = f"datasets/LOL/{dataset_choice}/low/{image_name}"
        high_path = f"datasets/LOL/{dataset_choice}/high/{image_name}"
        
        if os.path.exists(low_path):
            input_image = Image.open(low_path).convert('RGB')
            if os.path.exists(high_path):
                gt_img = Image.open(high_path).convert('RGB')
    
    if input_image is None:
        return None, None, "❌ Image not found"
    
    # Enhance
    enhanced_img = enhance_image(input_image)
    
    if enhanced_img is None:
        return None, None, "❌ Enhancement failed - model not loaded"
    
    # Calculate metrics
    metrics_md = calculate_metrics(input_image, enhanced_img, gt_img)
    
    return enhanced_img, metrics_md, "✅ Enhancement complete!"

def get_dataset_images(dataset):
    """Get list of images from dataset"""
    path = f"datasets/LOL/{dataset}/low"
    if os.path.exists(path):
        images = [os.path.basename(f) for f in natsorted(glob(f"{path}/*.png"))]
        return gr.update(choices=images, value=images[0] if images else None)
    return gr.update(choices=[], value=None)

# Create Gradio interface
with gr.Blocks(title="LLFormer - Low-Light Enhancement", theme=gr.themes.Soft()) as demo:
    
    gr.Markdown("""
    # 🌟 LLFormer - Ultra-High-Definition Low-Light Image Enhancement
    
    **AAAI 2023 Paper Demo** | Interactive low-light enhancement with complete metrics
    
    Upload your own image or select from LOL dataset to see enhancement results!
    """)
    
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 📂 Input Options")
            
            # Tab for upload vs dataset
            with gr.Tabs():
                with gr.Tab("📁 Upload Image"):
                    input_image = gr.Image(type="pil", label="Upload Low-Light Image")
                    upload_btn = gr.Button("✨ Enhance Image", variant="primary", size="lg")
                
                with gr.Tab("📚 LOL Dataset"):
                    dataset_choice = gr.Radio(
                        ["test", "train"], 
                        label="Select Dataset",
                        value="test"
                    )
                    image_dropdown = gr.Dropdown(
                        label="Select Image",
                        choices=[],
                        value=None
                    )
                    dataset_btn = gr.Button("✨ Enhance Selected", variant="primary", size="lg")
        
        with gr.Column(scale=2):
            gr.Markdown("### 🎨 Results")
            
            with gr.Row():
                output_image = gr.Image(type="numpy", label="Enhanced Image")
            
            status_text = gr.Textbox(label="Status", interactive=False)
            metrics_md = gr.Markdown("Metrics will appear here after enhancement")
    
    gr.Markdown("""
    ---
    ### 📊 About Metrics
    
    - **PSNR (Peak Signal-to-Noise Ratio)**: Higher is better (25-35 dB is excellent)
    - **SSIM (Structural Similarity)**: Range 0-1, closer to 1 is better (>0.8 is excellent)
    - **Brightness Gain**: Percentage increase in image brightness
    
    ### 📖 Reference
    
    Wang et al., "Ultra-High-Definition Low-Light Image Enhancement: A Benchmark and Transformer-Based Method", AAAI 2023
    
    [Paper](https://arxiv.org/pdf/2212.11548.pdf) | [Code](https://github.com/TaoWangzj/LLFormer)
    """)
    
    # Event handlers
    dataset_choice.change(
        fn=get_dataset_images,
        inputs=[dataset_choice],
        outputs=[image_dropdown]
    )
    
    upload_btn.click(
        fn=process_image,
        inputs=[input_image, gr.State(None), gr.State(None)],
        outputs=[output_image, metrics_md, status_text]
    )
    
    dataset_btn.click(
        fn=process_image,
        inputs=[gr.State(None), dataset_choice, image_dropdown],
        outputs=[output_image, metrics_md, status_text]
    )
    
    # Load dataset images on startup
    demo.load(
        fn=get_dataset_images,
        inputs=[dataset_choice],
        outputs=[image_dropdown]
    )

if __name__ == "__main__":
    demo.launch()

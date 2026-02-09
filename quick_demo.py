"""
Quick Demo: Low-Light Image Enhancement with LLFormer
Shows enhancement results and calculates PSNR metrics
"""

import torch
import numpy as np
import cv2
import os
from glob import glob
from natsort import natsorted
from model.LLFormer import LLFormer
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim
import torchvision.transforms.functional as TF
from PIL import Image
import time

def calculate_psnr(img1, img2):
    """Calculate PSNR between two images"""
    return psnr(img1, img2, data_range=255)

def calculate_ssim(img1, img2):
    """Calculate SSIM between two images"""
    return ssim(img1, img2, multichannel=True, channel_axis=2, data_range=255)

def enhance_image(model, image_path, device='cpu', patch_size=256):
    """Enhance a single low-light image"""
    # Read image
    img = Image.open(image_path).convert('RGB')
    original_size = img.size
    
    # Resize to compatible size (multiple of 16)
    h, w = img.height, img.width
    new_h = ((h // 16) * 16) if h > 16 else 16
    new_w = ((w // 16) * 16) if w > 16 else 16
    
    if (h, w) != (new_h, new_w):
        img = img.resize((new_w, new_h), Image.BICUBIC)
    
    # Convert to tensor
    input_tensor = TF.to_tensor(img).unsqueeze(0).to(device)
    
    # Enhance
    with torch.no_grad():
        enhanced = model(input_tensor)
    
    # Convert back to numpy
    enhanced = enhanced.squeeze(0).cpu().numpy()
    enhanced = np.transpose(enhanced, (1, 2, 0))
    enhanced = np.clip(enhanced * 255, 0, 255).astype(np.uint8)
    
    # Resize back to original size if needed
    if (new_h, new_w) != (h, w):
        enhanced = cv2.resize(enhanced, original_size, interpolation=cv2.INTER_CUBIC)
    
    return enhanced

print("="*80)
print("LLFormer Quick Demo - Low-Light Image Enhancement")
print("="*80)

# Setup
device = 'cpu'
test_low_dir = './datasets/LOL/test/low'
test_high_dir = './datasets/LOL/test/high'
output_dir = './demo_results'
os.makedirs(output_dir, exist_ok=True)

# Load model
print("\n[1/4] Loading LLFormer Model...")
model = LLFormer(
    inp_channels=3,
    out_channels=3,
    dim=16,
    num_blocks=[2,4,8,16],
    num_refinement_blocks=2,
    heads=[1,2,4,8],
    ffn_expansion_factor=2.66,
    bias=False,
    LayerNorm_type='WithBias',
    attention=True,
    skip=False
)

# Count parameters
total_params = sum(p.numel() for p in model.parameters())
print(f"   Model loaded successfully!")
print(f"   Parameters: {total_params/1e6:.2f}M")

model.to(device)
model.eval()

# Get test images
print("\n[2/4] Loading Test Images...")
low_images = natsorted(glob(os.path.join(test_low_dir, '*.png')))

if len(low_images) == 0:
    print("   ERROR: No test images found!")
    print(f"   Please check: {test_low_dir}")
    exit(1)

print(f"   Found {len(low_images)} test images")

# Process images
print("\n[3/4] Enhancing Images...")
psnr_scores = []
ssim_scores = []

# Process first 5 images for quick demo
num_to_process = min(5, len(low_images))

for idx, low_path in enumerate(low_images[:num_to_process]):
    print(f"\n   Processing image {idx+1}/{num_to_process}...")
    
    # Get corresponding high-light image
    img_name = os.path.basename(low_path)
    high_path = os.path.join(test_high_dir, img_name)
    
    # Enhance
    start_time = time.time()
    enhanced = enhance_image(model, low_path, device)
    process_time = time.time() - start_time
    
    # Save result
    output_path = os.path.join(output_dir, f'enhanced_{img_name}')
    cv2.imwrite(output_path, cv2.cvtColor(enhanced, cv2.COLOR_RGB2BGR))
    
    # Calculate metrics if ground truth exists
    if os.path.exists(high_path):
        gt_img = cv2.imread(high_path)
        gt_img = cv2.cvtColor(gt_img, cv2.COLOR_BGR2RGB)
        
        # Resize if needed
        if gt_img.shape != enhanced.shape:
            gt_img = cv2.resize(gt_img, (enhanced.shape[1], enhanced.shape[0]))
        
        psnr_val = calculate_psnr(gt_img, enhanced)
        ssim_val = calculate_ssim(gt_img, enhanced)
        
        psnr_scores.append(psnr_val)
        ssim_scores.append(ssim_val)
        
        print(f"      ✓ PSNR: {psnr_val:.2f} dB | SSIM: {ssim_val:.4f} | Time: {process_time:.2f}s")
    else:
        print(f"      ✓ Enhanced (no ground truth) | Time: {process_time:.2f}s")
    
    print(f"      Saved: {output_path}")

# Results
print("\n" + "="*80)
print("[4/4] RESULTS SUMMARY")
print("="*80)

if psnr_scores:
    avg_psnr = np.mean(psnr_scores)
    avg_ssim = np.mean(ssim_scores)
    
    print(f"\n📊 Average Metrics (on {len(psnr_scores)} images):")
    print(f"   • PSNR: {avg_psnr:.2f} dB")
    print(f"   • SSIM: {avg_ssim:.4f}")
    print("\n📌 Note: These results are with UNTRAINED model (random weights)")
    print("   For paper-quality results, train the model for 1000+ epochs")
else:
    print("\n⚠️  No ground truth images found for evaluation")

print(f"\n📁 Enhanced images saved to: {output_dir}")
print("\n✅ Demo completed successfully!")
print("="*80)

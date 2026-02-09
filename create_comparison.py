"""
Create visual comparison of low-light enhancement results
"""

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import cv2
import numpy as np
import os
from glob import glob
import matplotlib.pyplot as plt
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim

# Paths
low_dir = './datasets/LOL/test/low'
high_dir = './datasets/LOL/test/high'
enhanced_dir = './demo_results'
output_file = './demo_results/comparison_grid.png'

# Get first 4 enhanced images
enhanced_files = sorted(glob(os.path.join(enhanced_dir, 'enhanced_*.png')))[:4]

print("="*80)
print("Creating Visual Comparison...")
print("="*80)

# Create figure
fig, axes = plt.subplots(4, 3, figsize=(15, 20))
fig.suptitle('LLFormer: Low-Light Image Enhancement Results', fontsize=16, fontweight='bold')

psnr_scores = []
ssim_scores = []

for idx, enhanced_path in enumerate(enhanced_files):
    # Get filename
    basename = os.path.basename(enhanced_path).replace('enhanced_', '')
    
    # Load images
    low_img = cv2.imread(os.path.join(low_dir, basename))
    high_img = cv2.imread(os.path.join(high_dir, basename))
    enhanced_img = cv2.imread(enhanced_path)
    
    # Convert BGR to RGB
    low_img = cv2.cvtColor(low_img, cv2.COLOR_BGR2RGB)
    high_img = cv2.cvtColor(high_img, cv2.COLOR_BGR2RGB)
    enhanced_img = cv2.cvtColor(enhanced_img, cv2.COLOR_BGR2RGB)
    
    # Resize if needed
    if enhanced_img.shape != high_img.shape:
        enhanced_img = cv2.resize(enhanced_img, (high_img.shape[1], high_img.shape[0]))
    
    # Calculate metrics
    psnr_val = psnr(high_img, enhanced_img, data_range=255)
    ssim_val = ssim(high_img, enhanced_img, multichannel=True, channel_axis=2, data_range=255)
    
    psnr_scores.append(psnr_val)
    ssim_scores.append(ssim_val)
    
    # Display
    axes[idx, 0].imshow(low_img)
    axes[idx, 0].set_title(f'Low-Light Input', fontsize=10)
    axes[idx, 0].axis('off')
    
    axes[idx, 1].imshow(enhanced_img)
    axes[idx, 1].set_title(f'Enhanced Output\nPSNR: {psnr_val:.2f} dB | SSIM: {ssim_val:.4f}', fontsize=10)
    axes[idx, 1].axis('off')
    
    axes[idx, 2].imshow(high_img)
    axes[idx, 2].set_title(f'Ground Truth', fontsize=10)
    axes[idx, 2].axis('off')
    
    print(f"Image {idx+1}: {basename}")
    print(f"  PSNR: {psnr_val:.2f} dB")
    print(f"  SSIM: {ssim_val:.4f}")
    print()

plt.tight_layout()
plt.savefig(output_file, dpi=150, bbox_inches='tight')
print(f"✅ Comparison saved to: {output_file}")

# Summary
print("\n" + "="*80)
print("RESULTS SUMMARY")
print("="*80)
print(f"Average PSNR: {np.mean(psnr_scores):.2f} dB")
print(f"Average SSIM: {np.mean(ssim_scores):.4f}")
print("\n⚠️  NOTE: Model is UNTRAINED (random weights)")
print("   With proper training (1000+ epochs), expect:")
print("   • PSNR: 20-25 dB (state-of-the-art)")
print("   • SSIM: 0.80-0.90")
print("="*80)

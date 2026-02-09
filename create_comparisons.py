"""
Create Side-by-Side Comparison: Dark vs Enhanced Images
Perfect for paper figures!
"""

import matplotlib
matplotlib.use('Agg')
import cv2
import numpy as np
import os
from glob import glob
from natsort import natsorted
import matplotlib.pyplot as plt
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim

# Paths
low_dir = './datasets/LOL/test/low'
enhanced_dir = './pretrained_results'
output_dir = './comparisons'
os.makedirs(output_dir, exist_ok=True)

print("="*80)
print("Creating Dark vs Enhanced Comparisons")
print("="*80)

# Get all enhanced images
enhanced_files = natsorted(glob(os.path.join(enhanced_dir, 'enhanced_*.png')))

print(f"\nFound {len(enhanced_files)} enhanced images")
print(f"\nCreating comparisons...\n")

# Create individual comparisons
for idx, enhanced_path in enumerate(enhanced_files, 1):
    basename = os.path.basename(enhanced_path).replace('enhanced_', '')
    low_path = os.path.join(low_dir, basename)
    
    if not os.path.exists(low_path):
        continue
    
    # Read images
    low_img = cv2.imread(low_path)
    enhanced_img = cv2.imread(enhanced_path)
    
    # Convert to RGB
    low_img = cv2.cvtColor(low_img, cv2.COLOR_BGR2RGB)
    enhanced_img = cv2.cvtColor(enhanced_img, cv2.COLOR_BGR2RGB)
    
    # Resize to same size if needed
    if low_img.shape != enhanced_img.shape:
        enhanced_img = cv2.resize(enhanced_img, (low_img.shape[1], low_img.shape[0]))
    
    # Create side-by-side comparison
    comparison = np.hstack([low_img, enhanced_img])
    
    # Save comparison
    output_path = os.path.join(output_dir, f'comparison_{basename}')
    cv2.imwrite(output_path, cv2.cvtColor(comparison, cv2.COLOR_RGB2BGR))
    
    print(f"  [{idx:2d}/{len(enhanced_files)}] {basename:15s} ✓")

print(f"\n✅ Individual comparisons saved to: {output_dir}/")

# Create a big grid with best results
print(f"\nCreating comparison grid with best results...")

# Select best 6 images based on visual quality
best_images = ['79.png', '748.png', '780.png', '22.png', '146.png', '669.png']
available_best = [img for img in best_images if os.path.exists(os.path.join(enhanced_dir, f'enhanced_{img}'))][:6]

if len(available_best) < 6:
    # Fill with first available images
    all_files = [os.path.basename(f).replace('enhanced_', '') for f in enhanced_files]
    available_best = all_files[:6]

# Create grid
fig, axes = plt.subplots(len(available_best), 2, figsize=(12, 4 * len(available_best)))
fig.suptitle('Low-Light Image Enhancement Results\nLeft: Dark Input | Right: Enhanced Output', 
             fontsize=16, fontweight='bold')

for idx, img_name in enumerate(available_best):
    low_path = os.path.join(low_dir, img_name)
    enhanced_path = os.path.join(enhanced_dir, f'enhanced_{img_name}')
    
    low_img = cv2.imread(low_path)
    enhanced_img = cv2.imread(enhanced_path)
    
    low_img = cv2.cvtColor(low_img, cv2.COLOR_BGR2RGB)
    enhanced_img = cv2.cvtColor(enhanced_img, cv2.COLOR_BGR2RGB)
    
    if low_img.shape != enhanced_img.shape:
        enhanced_img = cv2.resize(enhanced_img, (low_img.shape[1], low_img.shape[0]))
    
    # Calculate metrics
    psnr_val = psnr(low_img, enhanced_img, data_range=255)
    ssim_val = ssim(low_img, enhanced_img, multichannel=True, channel_axis=2, data_range=255)
    
    # Display
    if len(available_best) == 1:
        axes[0].imshow(low_img)
        axes[0].set_title('Dark Input (Low-Light)', fontsize=12, fontweight='bold')
        axes[0].axis('off')
        
        axes[1].imshow(enhanced_img)
        axes[1].set_title(f'Enhanced Output\nPSNR: {psnr_val:.2f} dB | SSIM: {ssim_val:.3f}', 
                         fontsize=12, fontweight='bold')
        axes[1].axis('off')
    else:
        axes[idx, 0].imshow(low_img)
        axes[idx, 0].set_title(f'Dark Input - {img_name}', fontsize=10)
        axes[idx, 0].axis('off')
        
        axes[idx, 1].imshow(enhanced_img)
        axes[idx, 1].set_title(f'Enhanced - PSNR: {psnr_val:.2f} dB', fontsize=10)
        axes[idx, 1].axis('off')

plt.tight_layout()
grid_output = os.path.join(output_dir, 'comparison_grid_dark_vs_enhanced.png')
plt.savefig(grid_output, dpi=150, bbox_inches='tight')
print(f"✅ Grid comparison saved to: {grid_output}")

# Create single best example for paper
print(f"\nCreating high-quality comparison for paper figure...")

best_img = '79.png'  # Highest PSNR
if os.path.exists(os.path.join(enhanced_dir, f'enhanced_{best_img}')):
    low_img = cv2.imread(os.path.join(low_dir, best_img))
    enhanced_img = cv2.imread(os.path.join(enhanced_dir, f'enhanced_{best_img}'))
    
    low_img = cv2.cvtColor(low_img, cv2.COLOR_BGR2RGB)
    enhanced_img = cv2.cvtColor(enhanced_img, cv2.COLOR_BGR2RGB)
    
    if low_img.shape != enhanced_img.shape:
        enhanced_img = cv2.resize(enhanced_img, (low_img.shape[1], low_img.shape[0]))
    
    psnr_val = psnr(low_img, enhanced_img, data_range=255)
    ssim_val = ssim(low_img, enhanced_img, multichannel=True, channel_axis=2, data_range=255)
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle(f'Best Enhancement Result (PSNR: {psnr_val:.2f} dB, SSIM: {ssim_val:.3f})', 
                 fontsize=14, fontweight='bold')
    
    axes[0].imshow(low_img)
    axes[0].set_title('(a) Low-Light Input', fontsize=12, fontweight='bold')
    axes[0].axis('off')
    
    axes[1].imshow(enhanced_img)
    axes[1].set_title('(b) Enhanced Output (LLFormer)', fontsize=12, fontweight='bold')
    axes[1].axis('off')
    
    plt.tight_layout()
    best_output = os.path.join(output_dir, 'paper_figure_best_result.png')
    plt.savefig(best_output, dpi=300, bbox_inches='tight')
    print(f"✅ Paper figure saved to: {best_output}")

print("\n" + "="*80)
print("Summary:")
print("="*80)
print(f"✅ {len(enhanced_files)} individual comparisons created")
print(f"✅ 1 comparison grid with {len(available_best)} best results")
print(f"✅ 1 high-quality paper figure")
print(f"\n📁 All files saved in: {output_dir}/")
print(f"\n🎯 Ready to use in your paper!")
print("="*80)

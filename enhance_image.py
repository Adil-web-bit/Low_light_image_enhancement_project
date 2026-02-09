"""
🎯 Simple Low-Light Image Enhancer
Just run this script and enhance any dark image!
"""

import torch
import cv2
import numpy as np
import os
from PIL import Image
import torchvision.transforms.functional as TF
from model.LLFormer import LLFormer
from tkinter import Tk, filedialog
import time

def enhance_image(model, input_path, output_path, device='cpu'):
    """Enhance a single image"""
    print(f"\n📸 Processing: {os.path.basename(input_path)}")
    
    # Read image
    img = Image.open(input_path).convert('RGB')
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
    print("   ⏳ Enhancing...")
    start_time = time.time()
    with torch.no_grad():
        enhanced = model(input_tensor)
    process_time = time.time() - start_time
    
    # Convert back to image
    enhanced = enhanced.squeeze(0).cpu().numpy()
    enhanced = np.transpose(enhanced, (1, 2, 0))
    enhanced = np.clip(enhanced * 255, 0, 255).astype(np.uint8)
    
    # Resize back to original size if needed
    if (new_h, new_w) != (h, w):
        enhanced = cv2.resize(enhanced, original_size, interpolation=cv2.INTER_CUBIC)
    
    # Save
    cv2.imwrite(output_path, cv2.cvtColor(enhanced, cv2.COLOR_RGB2BGR))
    
    print(f"   ✅ Done in {process_time:.1f}s")
    print(f"   💾 Saved to: {output_path}")
    
    return enhanced

def create_comparison(input_path, output_path, comparison_path):
    """Create side-by-side comparison"""
    input_img = cv2.imread(input_path)
    output_img = cv2.imread(output_path)
    
    # Resize to same height
    h = input_img.shape[0]
    output_img = cv2.resize(output_img, (output_img.shape[1], h))
    
    # Stack horizontally
    comparison = np.hstack([input_img, output_img])
    
    # Add labels
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(comparison, 'DARK INPUT', (20, 40), font, 1.2, (0, 255, 0), 2)
    cv2.putText(comparison, 'ENHANCED OUTPUT', (input_img.shape[1] + 20, 40), font, 1.2, (0, 255, 0), 2)
    
    cv2.imwrite(comparison_path, comparison)
    print(f"   📊 Comparison saved to: {comparison_path}")

print("="*80)
print("🌟 LLFormer - Low-Light Image Enhancer")
print("="*80)

# Load model
print("\n[1/3] Loading model...")
device = 'cpu'
weights_path = './checkpoints/LOL/models/model_bestPSNR.pth'

if not os.path.exists(weights_path):
    print(f"\n❌ ERROR: Model not found at {weights_path}")
    print("   Please download the pretrained model first!")
    input("\nPress Enter to exit...")
    exit(1)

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
print("   ✅ Model loaded!")

# Select image
print("\n[2/3] Select your dark image...")
print("   📂 Opening file browser...")

root = Tk()
root.withdraw()
root.attributes('-topmost', True)

input_path = filedialog.askopenfilename(
    title="Select a Low-Light Image",
    filetypes=[
        ("Image files", "*.png *.jpg *.jpeg *.JPG *.PNG"),
        ("All files", "*.*")
    ]
)

if not input_path:
    print("   ❌ No file selected!")
    input("\nPress Enter to exit...")
    exit(1)

print(f"   ✅ Selected: {os.path.basename(input_path)}")

# Create output directory
output_dir = './my_results'
os.makedirs(output_dir, exist_ok=True)

# Generate output filenames
basename = os.path.splitext(os.path.basename(input_path))[0]
output_path = os.path.join(output_dir, f'enhanced_{basename}.png')
comparison_path = os.path.join(output_dir, f'comparison_{basename}.png')

# Enhance
print("\n[3/3] Enhancing image...")
enhanced = enhance_image(model, input_path, output_path, device)

# Create comparison
print("\n   📊 Creating comparison...")
create_comparison(input_path, output_path, comparison_path)

# Open results
print("\n" + "="*80)
print("🎉 SUCCESS!")
print("="*80)
print(f"\n📁 Your enhanced images:")
print(f"   • Enhanced: {output_path}")
print(f"   • Comparison: {comparison_path}")

# Ask to open
choice = input("\n🖼️  Open results now? (y/n): ")
if choice.lower() in ['y', 'yes']:
    os.startfile(comparison_path)
    os.startfile(output_path)

print("\n✅ Done! You can close this window.")
input("\nPress Enter to exit...")

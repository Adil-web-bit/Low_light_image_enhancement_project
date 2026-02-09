"""
Download Pretrained LLFormer Model for LOL Dataset
This gives you paper-quality results WITHOUT training!
"""

import os
import gdown

print("="*80)
print("Downloading Pretrained LLFormer Model")
print("="*80)

# Create directory
os.makedirs("checkpoints/LOL/models", exist_ok=True)

# Google Drive folder: https://drive.google.com/drive/folders/1J7NvvPsCtT0j8Rd9ombJ6sVIC6v0Xweb
# Direct link to model file
model_url = "https://drive.google.com/uc?id=1QYr0bn1DEsLJPgXjKjiar0fP-MTuni24"
output_path = "checkpoints/LOL/models/model_bestPSNR.pth"

print(f"\n📥 Downloading from Google Drive...")
print(f"   Destination: {output_path}")
print(f"   File size: ~100 MB")
print(f"\n   This may take a few minutes...\n")

try:
    gdown.download(model_url, output_path, quiet=False)
    print(f"\n✅ Download complete!")
    print(f"   Saved to: {output_path}")
    print(f"\n🎯 You can now run:")
    print(f"   python test_pretrained.py")
except Exception as e:
    print(f"\n❌ Automatic download failed: {e}")
    print(f"\n📝 Manual Download Instructions:")
    print(f"   1. Visit: https://drive.google.com/drive/folders/1J7NvvPsCtT0j8Rd9ombJ6sVIC6v0Xweb")
    print(f"   2. Download 'model_bestPSNR.pth'")
    print(f"   3. Place it in: checkpoints/LOL/models/")

print("="*80)

"""
Quick check if pretrained model is downloaded correctly
"""

import os

model_path = "./checkpoints/LOL/models/model_bestPSNR.pth"

print("="*80)
print("Checking Pretrained Model Status")
print("="*80)

if os.path.exists(model_path):
    size_mb = os.path.getsize(model_path) / (1024 * 1024)
    print(f"\n✅ Model found!")
    print(f"   Location: {model_path}")
    print(f"   Size: {size_mb:.2f} MB")
    
    if size_mb < 50:
        print(f"\n⚠️  Warning: File size seems small (expected ~100 MB)")
        print(f"   The file might be incomplete. Please re-download.")
    else:
        print(f"\n🎯 Model looks good! You can now run:")
        print(f"   python test_pretrained.py")
else:
    print(f"\n❌ Model NOT found!")
    print(f"   Expected location: {model_path}")
    print(f"\n📥 Download Instructions:")
    print(f"   1. Visit: https://drive.google.com/drive/folders/1J7NvvPsCtT0j8Rd9ombJ6sVIC6v0Xweb")
    print(f"   2. Download 'model_bestPSNR.pth'")
    print(f"   3. Place it in: checkpoints/LOL/models/")
    print(f"\n   Alternative (Baidu):")
    print(f"   https://pan.baidu.com/s/18QBMVHWGfvnlMKF-g0go9Q?pwd=41ty")

print("="*80)

"""
Start Full Training for Paper-Quality Results
Run this overnight/multiple days for best results
"""

import subprocess
import sys

print("="*80)
print("LLFormer Training for Paper Publication")
print("="*80)

print("\nTraining Configuration:")
print("  • Dataset: LOL (485 training pairs, 15 test pairs)")
print("  • Epochs: 4000 (recommended for paper)")
print("  • Batch Size: 8")
print("  • Expected Time: 7-10 days on CPU (or 1-2 days on GPU)")
print("  • Expected PSNR: 20-25 dB")
print("  • Expected SSIM: 0.80-0.90")

choice = input("\nDo you want to start training now? (yes/no): ")

if choice.lower() in ['yes', 'y']:
    print("\n🚀 Starting training...")
    print("💡 Tip: This will take several days. Keep your computer running!")
    
    # Use the original config for full training
    cmd = [
        sys.executable,
        "train.py",
        "-yml_path",
        "./configs/LOL/train/training_LOL.yaml"
    ]
    
    subprocess.run(cmd)
else:
    print("\n📝 To train later, run:")
    print(f'   python start_training.py')
    print("\n   Or manually:")
    print('   python train.py -yml_path "./configs/LOL/train/training_LOL.yaml"')

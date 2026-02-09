"""
Auto-download model and sample images for Streamlit Cloud deployment
"""
import os
import gdown
from pathlib import Path

def download_pretrained_model():
    """Download pretrained model from Google Drive"""
    model_dir = Path("checkpoints/LOL/models")
    model_path = model_dir / "model_bestPSNR.pth"
    
    if model_path.exists():
        print(f"✓ Model already exists at {model_path}")
        return True
    
    print("Downloading pretrained model (282 MB)...")
    model_dir.mkdir(parents=True, exist_ok=True)
    
    # Google Drive link for pretrained model
    # Replace this with your actual Google Drive shareable link
    model_url = "https://drive.google.com/uc?id=1GUxEq_qgNW6RZaECsviyPdDTjShCKeLu"
    
    try:
        gdown.download(model_url, str(model_path), quiet=False)
        print(f"✓ Model downloaded successfully to {model_path}")
        return True
    except Exception as e:
        print(f"✗ Error downloading model: {e}")
        return False

def download_sample_dataset():
    """Download sample LOL test images from Google Drive"""
    test_low_dir = Path("datasets/LOL/test/low")
    test_high_dir = Path("datasets/LOL/test/high")
    
    if test_low_dir.exists() and len(list(test_low_dir.glob("*.png"))) > 0:
        print(f"✓ Dataset already exists")
        return True
    
    print("Downloading LOL test dataset (15 images)...")
    test_low_dir.mkdir(parents=True, exist_ok=True)
    test_high_dir.mkdir(parents=True, exist_ok=True)
    
    # Google Drive link for LOL test dataset (compressed)
    # Replace with your actual dataset link
    dataset_url = "https://drive.google.com/uc?id=YOUR_DATASET_ID_HERE"
    dataset_zip = "lol_test.zip"
    
    try:
        # Download and extract
        # gdown.download(dataset_url, dataset_zip, quiet=False)
        # import zipfile
        # with zipfile.ZipFile(dataset_zip, 'r') as zip_ref:
        #     zip_ref.extractall('datasets/LOL/test')
        # os.remove(dataset_zip)
        
        print("⚠ Please upload dataset manually or update dataset_url in setup_cloud.py")
        print(f"  - Place low-light images in: {test_low_dir}")
        print(f"  - Place ground truth in: {test_high_dir}")
        return False
    except Exception as e:
        print(f"Note: {e}")
        return False

def setup_directories():
    """Create necessary directories"""
    dirs = [
        "checkpoints/LOL/models",
        "datasets/LOL/test/low",
        "datasets/LOL/test/high",
        "datasets/LOL/train/low", 
        "datasets/LOL/train/high"
    ]
    
    for dir_path in dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
    
    print("✓ Directory structure created")

if __name__ == "__main__":
    print("=" * 50)
    print("Setting up LLFormer for Streamlit Cloud")
    print("=" * 50)
    
    setup_directories()
    download_pretrained_model()
    download_sample_dataset()
    
    print("\n" + "=" * 50)
    print("Setup complete!")
    print("=" * 50)

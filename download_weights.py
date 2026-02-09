import os
import gdown

# Create checkpoints directory
os.makedirs("checkpoints/LOL/models", exist_ok=True)

# Google Drive link for LOL pretrained model
# From the paper: https://drive.google.com/drive/folders/1J7NvvPsCtT0j8Rd9ombJ6sVIC6v0Xweb?usp=share_link
# Direct file ID for model_bestPSNR.pth
file_id = "1J7NvvPsCtT0j8Rd9ombJ6sVIC6v0Xweb"
url = f"https://drive.google.com/drive/folders/{file_id}"

print("Downloading pretrained LLFormer model for LOL dataset...")
print("Note: You may need to download manually from:")
print("https://drive.google.com/drive/folders/1J7NvvPsCtT0j8Rd9ombJ6sVIC6v0Xweb?usp=share_link")
print("\nPlace the downloaded 'model_bestPSNR.pth' file in:")
print("./checkpoints/LOL/models/model_bestPSNR.pth")

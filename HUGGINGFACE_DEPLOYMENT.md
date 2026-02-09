# 🤗 Hugging Face Spaces - Step by Step Deployment

## ✅ Tumhara Account Ready Hai!

Username: **muhammad-adil**

---

## 🚀 Deployment Steps (5 Minutes!)

### **Step 1: Create New Space**

1. **Visit:** https://huggingface.co/new-space

2. **Fill Form:**
   ```
   Owner: muhammad-adil
   Space name: llformer-demo
   License: MIT
   Select SDK: Streamlit
   Space hardware: CPU basic (free)
   ```

3. **Click:** "Create Space"

---

### **Step 2: Upload Files (2 Methods)**

#### **Method A: Upload via Website** (Recommended!)

1. **Space create hone ke baad**, **Files** tab par jao

2. **Upload these files:**
   ```
   Click "Add file" → "Upload files"
   
   Upload in order:
   📁 All project files from your local folder
   ⚠️ EXCEPT: .venv/, datasets/, checkpoints/ folders
   ```

3. **Important files to upload:**
   - ✅ `README_HF.md` → Rename to `README.md`
   - ✅ `app.py`
   - ✅ `webapp.py`
   - ✅ `requirements.txt`
   - ✅ `packages.txt`
   - ✅ `.streamlit/config.toml`
   - ✅ All `.py` files from `model/`, `utils/`, `transform/`, `WT/`

#### **Method B: Git Push** (Advanced)

```bash
# Clone your new Space
git clone https://huggingface.co/spaces/muhammad-adil/llformer-demo
cd llformer-demo

# Copy files from your project
# (excluding .venv, datasets, checkpoints)

# Add Hugging Face specific files
cp ../LLFormer-main/README_HF.md README.md
cp ../LLFormer-main/app.py .
cp -r ../LLFormer-main/model .
cp -r ../LLFormer-main/utils .
# ... copy other necessary files

# Push to Hugging Face
git add .
git commit -m "Initial deployment"
git push
```

---

### **Step 3: Upload Model File** (IMPORTANT!)

**Model file (282 MB) separately upload karni hogi:**

1. **Files tab** mein jao

2. **Create folder structure:**
   - Click **"Add file"** → **"Create a new file"**
   - File name: `checkpoints/LOL/models/.gitkeep`
   - Commit

3. **Upload model:**
   - **"Add file"** → **"Upload files"**
   - Browse: `checkpoints/LOL/models/model_bestPSNR.pth` (282 MB)
   - **Commit changes**

**Model location:**
```
Your local: 
c:\Users\AT\OneDrive - University of Engineering and Technology Taxila\Desktop\LLFormer-main\checkpoints\LOL\models\model_bestPSNR.pth
```

---

### **Step 4: Upload Sample Dataset** (Optional)

**For demo purposes, upload 5-10 images:**

1. Create folders:
   ```
   datasets/LOL/test/low/
   datasets/LOL/test/high/
   ```

2. Upload sample images:
   - Pick 5-10 best images from your local dataset
   - Upload to respective folders

**Or skip this** - app will show error message with instructions

---

### **Step 5: Wait for Build** ⏳

```
🔄 Building Space... (3-5 minutes)
📦 Installing dependencies...
✅ Running!
```

**Your Space URL:**
```
https://huggingface.co/spaces/muhammad-adil/llformer-demo
```

---

## 🎯 Quick Upload Checklist

Minimum required files:

```
✅ README.md (from README_HF.md)
✅ app.py
✅ webapp.py
✅ requirements.txt
✅ packages.txt
✅ .streamlit/config.toml

✅ model/LLFormer.py
✅ utils/*.py (all files)
✅ transform/*.py (all files)
✅ WT/*.py (all files)
✅ warmup_scheduler/*.py (all files)

✅ checkpoints/LOL/models/model_bestPSNR.pth (282 MB)
✅ datasets/LOL/test/low/*.png (5-10 images)
✅ datasets/LOL/test/high/*.png (5-10 matching images)
```

---

## 🔧 Troubleshooting

### ❌ "No module named 'model'"
**Fix:** Make sure `model/` folder uploaded with all `.py` files

### ❌ "Model file not found"
**Fix:** Upload `model_bestPSNR.pth` to `checkpoints/LOL/models/`

### ❌ "Build failed"
**Fix:** Check **Logs** tab for error details
- Usually missing dependencies in `requirements.txt`
- Or incorrect file paths

### ❌ "Out of memory"
**Fix:** 
- Use CPU basic (free tier)
- Don't load all 485 train images at once
- Process one image at a time (already handled in code)

---

## 📊 After Deployment

### **Test Your Space:**

1. Open: `https://huggingface.co/spaces/muhammad-adil/llformer-demo`
2. Select LOL Test dataset
3. Choose an image
4. Click "Enhance"
5. Verify metrics appear

### **Share Your Work:**

```markdown
🔗 Live Demo: https://huggingface.co/spaces/muhammad-adil/llformer-demo

Try our interactive LLFormer demo - enhance low-light images 
and see paper-ready PSNR/SSIM metrics in real-time!
```

---

## 💡 Next Steps

1. **Public vs Private:**
   - Free tier = Public spaces
   - Paid ($9/month) = Private spaces

2. **Upgrade Hardware:**
   - Free: CPU basic
   - Paid: GPU T4 (faster inference)

3. **Custom Domain:**
   - Available in paid tier

---

## 📝 Important Notes

- ✅ **No Google Drive needed** - direct file upload!
- ✅ **282 MB model** - no problem, Hugging Face supports it
- ✅ **Free forever** - public spaces remain free
- ✅ **Good for papers** - respected platform in ML community
- ✅ **Easy updates** - just upload new files, auto-rebuilds

---

## 🆘 Need Help?

**Hugging Face Community:** https://discuss.huggingface.co/

**Common issues already solved in our config:**
- OpenCV dependencies → `packages.txt`
- Streamlit version → `requirements.txt`
- File paths → `app.py` handles it

---

**Ready! Ab sirf files upload karo!** 🚀

Visit: https://huggingface.co/new-space

# 📦 GitHub + Streamlit Cloud - Quick Setup

## ✅ Files Tayar Hain (Created)

### 1. **requirements.txt**
   - All Python dependencies listed
   - Ready for Streamlit Cloud

### 2. **.streamlit/config.toml**
   - App configuration
   - Theme settings

### 3. **.gitignore**
   - Excludes large files (model, dataset)
   - Excludes virtual environment
   - Keeps repo clean

### 4. **setup_cloud.py**
   - Auto-downloads model from Google Drive
   - Sets up directories

### 5. **DEPLOYMENT.md**
   - Complete deployment guide
   - Step-by-step instructions
   - Troubleshooting tips

### 6. **webapp.py** (Updated)
   - Added cloud setup check
   - Auto-runs setup on first load

---

## 🎯 Ab Kya Karna Hai

### Step 1: Model Google Drive Par Upload Karo

```bash
# Your model location:
checkpoints/LOL/models/model_bestPSNR.pth (282 MB)
```

**Upload karo:**
1. Google Drive open karo
2. `model_bestPSNR.pth` upload karo
3. Right-click → Get shareable link
4. Link se FILE_ID nikalo:
   ```
   https://drive.google.com/file/d/1GUxEq_qgNW6RZaECsviyPdDTjShCKeLu/view
                                   ↑ Ye wala part ↑
   ```

### Step 2: Update setup_cloud.py

File open karo: [setup_cloud.py](setup_cloud.py)

Line 22 par update karo:
```python
# OLD (default example):
model_url = "https://drive.google.com/uc?id=1GUxEq_qgNW6RZaECsviyPdDTjShCKeLu"

# NEW (tumhari actual FILE_ID):
model_url = "https://drive.google.com/uc?id=YOUR_ACTUAL_FILE_ID_HERE"
```

### Step 3: GitHub Repo Banao

```bash
# Terminal mein run karo:
git init
git add .
git commit -m "LLFormer webapp ready for Streamlit Cloud"

# GitHub par repo create karo, then:
git remote add origin https://github.com/YOUR_USERNAME/LLFormer-webapp.git
git branch -M main
git push -u origin main
```

### Step 4: Streamlit Cloud Par Deploy

1. **Visit:** https://streamlit.io/cloud
2. **Sign in** with GitHub
3. **Click "New app"**
4. **Configure:**
   - Repository: `YOUR_USERNAME/LLFormer-webapp`
   - Branch: `main`
   - Main file: `webapp.py`
5. **Click "Deploy!"**
6. **Wait** 5-10 minutes (pehli baar slow hai)

### Step 5: Test Your App

```
Your URL: https://YOUR_USERNAME-llformer-webapp.streamlit.app

Test karo:
- ✅ Model download ho raha hai?
- ✅ Images load ho rahe hain?
- ✅ Enhancement kaam kar rahi hai?
- ✅ Metrics show ho rahe hain?
```

---

## 📁 Dataset Options

### Option A: Minimal Dataset (Recommended for Cloud)

Sirf 5-10 best images upload karo:

```bash
# Select these from your LOL test folder:
1.png, 79.png, 111.png, 493.png, 665.png

# Upload to Google Drive as zip
# Update setup_cloud.py accordingly
```

### Option B: Full Dataset (Use Git LFS)

Agar complete dataset chahiye:

```bash
# Install Git LFS
git lfs install

# Track large files
git lfs track "datasets/LOL/test/low/*.png"
git lfs track "datasets/LOL/test/high/*.png"

# Commit and push
git add .gitattributes
git add datasets/
git commit -m "Add dataset with LFS"
git push
```

**Note:** Git LFS free tier = 1 GB bandwidth/month

---

## 🚀 Ready to Deploy?

```bash
# Final checklist:
[x] Model uploaded to Google Drive ✅
[x] Google Drive link updated in setup_cloud.py ✅
[x] Git repo created ✅
[x] Files pushed to GitHub ✅
[ ] Streamlit Cloud account created → DO THIS NOW
[ ] App deployed → DO THIS NOW
[ ] Test online app → DO THIS NOW
```

---

## 💡 Quick Commands

```bash
# Check git status
git status

# See what will be committed
git ls-files

# Check repo size
du -sh .git

# Push updates after changes
git add .
git commit -m "Updated features"
git push
```

---

## 📞 Agar Problem Ho?

**Common fixes:**

1. **"Model not downloading"**
   - Check Google Drive sharing = "Anyone with link"
   - Verify FILE_ID in setup_cloud.py

2. **"Git push rejected (file too large)"**
   - Check .gitignore includes the file
   - Run: `git rm --cached <large_file>`

3. **"Streamlit app crash"**
   - Check logs on Streamlit Cloud dashboard
   - Verify requirements.txt has correct versions

4. **"Out of memory"**
   - Normal for free tier
   - Process one image at a time (already done)
   - Consider upgrading to paid tier

---

**All set! Ab deploy karo! 🚀**

Open [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

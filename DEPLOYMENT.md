# 🚀 LLFormer Streamlit Cloud Deployment Guide

## 📋 Pre-Deployment Checklist

### 1. **Prepare Model File for Google Drive**

Tumhara model **282 MB** hai, Git mein upload nahi ho sakta (100 MB limit). Google Drive par upload karo:

```bash
# Local model location
checkpoints/LOL/models/model_bestPSNR.pth (282 MB)
```

**Steps:**
1. Google Drive par `model_bestPSNR.pth` upload karo
2. Right-click → Get shareable link
3. Link format: `https://drive.google.com/file/d/FILE_ID/view?usp=sharing`
4. Extract FILE_ID from link
5. Update [setup_cloud.py](setup_cloud.py) line 22:
   ```python
   model_url = "https://drive.google.com/uc?id=YOUR_FILE_ID_HERE"
   ```

### 2. **Prepare Dataset (Optional)**

LOL dataset **bhi bari hai** (15 test images ~50 MB). Options:

**Option A: Upload essential images only**
- 5-10 best test images upload karo Google Drive par
- Zip file banao: `lol_test_sample.zip`
- Update [setup_cloud.py](setup_cloud.py) line 40

**Option B: Skip dataset in cloud**
- Demo images hardcode kar do webapp mein
- Ya placeholder images use karo

### 3. **Create GitHub Repository**

```bash
# Initialize Git (if not already)
git init

# Add files
git add .
git commit -m "Initial commit - LLFormer for Streamlit Cloud"

# Create repo on GitHub then:
git remote add origin https://github.com/YOUR_USERNAME/LLFormer-webapp.git
git branch -M main
git push -u origin main
```

**Important:** `.gitignore` already configured to exclude:
- ✅ Large model files (*.pth)
- ✅ Dataset images
- ✅ Virtual environment (.venv/)
- ✅ Cache files

---

## 🌐 Streamlit Cloud Deployment

### Step 1: Create Streamlit Cloud Account

1. Visit: https://streamlit.io/cloud
2. Sign up with **same GitHub account**
3. Free tier includes:
   - Unlimited public apps
   - 1 GB RAM per app
   - Community sharing

### Step 2: Deploy App

1. **Dashboard:** https://share.streamlit.io/
2. Click **"New app"**
3. Fill deployment form:
   ```
   Repository: YOUR_USERNAME/LLFormer-webapp
   Branch: main
   Main file path: webapp.py
   ```
4. Click **"Deploy!"**

### Step 3: Wait for Build

```
⏳ Installing dependencies... (3-5 minutes)
⏳ Downloading model from Google Drive... (1-2 minutes)
✅ App is live!
```

Your app URL: `https://YOUR_USERNAME-llformer-webapp.streamlit.app`

---

## ⚙️ Configuration Files (Already Created)

### ✅ `requirements.txt`
Contains all Python dependencies:
- torch==2.10.0
- streamlit==1.54.0
- opencv-python
- scikit-image
- etc.

### ✅ `.streamlit/config.toml`
Streamlit app settings:
- Theme colors
- Server configuration
- Upload size limits (200 MB)

### ✅ `.gitignore`
Excludes large files from Git:
- Model files (*.pth)
- Datasets
- Virtual environment
- Cache

### ✅ `setup_cloud.py`
Auto-downloads model on first run

---

## 🔧 Troubleshooting

### ❌ "Model file not found"
**Solution:** Update Google Drive link in [setup_cloud.py](setup_cloud.py):
```python
model_url = "https://drive.google.com/uc?id=YOUR_ACTUAL_FILE_ID"
```

### ❌ "Out of memory"
**Solution:** Streamlit Free tier = 1 GB RAM
- Use CPU version of PyTorch (already configured)
- Process images one at a time (already implemented)
- Reduce batch size if needed

### ❌ "Dependency installation failed"
**Solution:** Check [requirements.txt](requirements.txt)
- Ensure compatible versions
- Remove unnecessary packages

### ❌ "App keeps restarting"
**Solution:** 
- Check Streamlit Cloud logs
- Verify model downloads successfully
- Ensure [setup_cloud.py](setup_cloud.py) doesn't have errors

---

## 📊 Expected Performance

| Metric | Local | Streamlit Cloud |
|--------|-------|-----------------|
| **Startup Time** | 2-3 seconds | 30-60 seconds (first load) |
| **Enhancement Time** | 1-2 seconds | 3-5 seconds (CPU only) |
| **RAM Usage** | ~500 MB | ~800 MB |
| **Concurrent Users** | 1 | Multiple (limited by free tier) |

---

## 🎯 Post-Deployment

### Update Your Paper/Thesis

```markdown
**Live Demo:** https://YOUR_USERNAME-llformer-webapp.streamlit.app

Readers can test the model interactively using our Streamlit web interface,
which provides complete quantitative metrics (PSNR, SSIM) for all 15 LOL
test images.
```

### Share with Reviewers

```
Subject: LLFormer Demo - Interactive Results

Dear Reviewer,

Please try our live demo:
🔗 https://YOUR_USERNAME-llformer-webapp.streamlit.app

You can:
- Browse all 15 LOL test images
- See real-time enhancement
- View complete PSNR/SSIM metrics
- Compare with ground truth

Best regards
```

---

## 🔄 Updating Deployed App

```bash
# Make changes to code
git add .
git commit -m "Updated UI/features"
git push

# Streamlit Cloud automatically redeploys! (2-3 minutes)
```

---

## 💰 Cost

**FREE tier includes:**
- ✅ Unlimited public apps
- ✅ Community support
- ✅ Automatic SSL
- ✅ GitHub integration

**Paid tier ($20/month)** if you need:
- Private apps
- More resources (RAM/CPU)
- Password protection

---

## 📝 Checklist Before Going Live

- [ ] Model uploaded to Google Drive
- [ ] Google Drive link updated in `setup_cloud.py`
- [ ] GitHub repo created and pushed
- [ ] `.gitignore` includes large files
- [ ] `requirements.txt` has all dependencies
- [ ] Tested locally that `webapp.py` works
- [ ] Streamlit Cloud account created
- [ ] App deployed and tested online
- [ ] URL shared in paper/documentation

---

## 🆘 Need Help?

**Streamlit Community:** https://discuss.streamlit.io/
**Streamlit Docs:** https://docs.streamlit.io/

**Common Issues:**
1. Model download fails → Check Google Drive sharing settings (Anyone with link can view)
2. Out of memory → Use smaller images or upgrade to paid tier
3. Slow loading → Expected on free tier, consider caching optimization

---

**Ready to deploy? Follow steps above! 🚀**

Agar koi problem aye to batao, main help karunga!

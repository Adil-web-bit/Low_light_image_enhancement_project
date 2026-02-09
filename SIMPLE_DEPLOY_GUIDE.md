# 🚀 SIMPLE DEPLOYMENT - BAS 3 STEPS!

## ✅ STEP 1: Create Space (2 minutes)

**Double-click:** `DEPLOY_NOW.bat` (browser khulega)

**Ya manually open:** https://huggingface.co/new-space

**Fill karo:**
```
Space name: llformer-demo
SDK: Gradio  ← YE SELECT KARO (orange)
Template: Blank
Hardware: CPU Basic - Free
```

**Click:** "Create Space"

---

## ✅ STEP 2: Upload Files (5 minutes)

**Space create hone ke baad, "Files" tab par jao**

### Upload ye files (simple drag & drop):

**Main files:**
```
✅ app_gradio.py
✅ requirements_gradio.txt  →  RENAME to "requirements.txt"  
✅ README_HF.md  →  RENAME to "README.md"
```

**Folders** (sab ek saath drag karo):
```
✅ model/
✅ utils/
✅ transform/
✅ WT/
✅ warmup_scheduler/
```

---

## ✅ STEP 3: Upload Model (3 minutes)

**IMPORTANT - 282 MB file:**

1. **Files tab** → "Add file" → "Create a new file"
   - Type: `checkpoints/LOL/models/.gitkeep`
   - Commit

2. **"Add file"** → **"Upload files"**
   - Go to folder: `checkpoints\LOL\models\`
   - Select: `model_bestPSNR.pth` (282 MB)
   - Upload (2-3 min)
   - Commit

---

## ⏳ STEP 4: Wait

```
Building... (3-5 minutes)
Installing dependencies...
✅ DONE!
```

**Your app:** https://huggingface.co/spaces/muhammad-adil/llformer-demo

---

## 📁 Quick Reference

**Files in your folder:**
- ✅ `app_gradio.py` - Main app (Gradio version - better than Streamlit!)
- ✅ `requirements_gradio.txt` - Dependencies
- ✅ `README_HF.md` - Space config
- ✅ `DEPLOY_NOW.bat` - Helper script (double-click this!)

---

## 🎯 Folder Structure on Hugging Face

```
llformer-demo/
├── README.md (from README_HF.md)
├── requirements.txt (from requirements_gradio.txt)
├── app_gradio.py
├── model/
│   └── LLFormer.py
├── utils/
├── transform/
├── WT/
├── warmup_scheduler/
└── checkpoints/
    └── LOL/
        └── models/
            └── model_bestPSNR.pth (282 MB)
```

---

## 🆘 Problems?

**Can't find model?**
- Upload phir se - exact path: `checkpoints/LOL/models/model_bestPSNR.pth`

**Build failing?**
- Check "Logs" tab
- Usually missing file - check all folders uploaded

**App not working?**
- Wait 5 minutes after upload
- Refresh page
- Check model uploaded correctly

---

## 🎉 Success!

**After 10-15 minutes total:**
- App live at: https://huggingface.co/spaces/muhammad-adil/llformer-demo
- Share with friends! 
- Show to professors!
- Include in paper!

---

**🔥 READY? DOUBLE-CLICK: `DEPLOY_NOW.bat`**

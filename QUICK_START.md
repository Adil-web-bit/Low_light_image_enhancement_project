# 🌟 LLFormer - Quick Start Guide

## 🚀 SUBHA UTHKE RUN KARNA (3 WAYS)

### ⭐ METHOD 1: DOUBLE-CLICK (EASIEST!)
1. **START_LLFORMER.bat** pe double-click karo
2. Browser khul jayega automatically: http://localhost:8501
3. **Done!** ✅

---

### ⚡ METHOD 2: PowerShell Command (Fast)
```powershell
& "C:/Users/AT/OneDrive - University of Engineering and Technology Taxila/Desktop/LLFormer-main/.venv/Scripts/python.exe" -m streamlit run webapp.py
```

**Steps:**
1. PowerShell kholo (project folder me)
2. Upar wala command copy-paste karo
3. Enter dabao
4. Browser me jao: http://localhost:8501

---

### 📝 METHOD 3: Step-by-Step (Manual)
```powershell
# Step 1: Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Step 2: Start webapp
python -m streamlit run webapp.py
```

**Steps:**
1. PowerShell kholo
2. Pehla command run karo (venv activate)
3. Dusra command run karo (streamlit start)
4. Browser: http://localhost:8501

---

## 🎯 WEBAPP USE KARNA

### Sidebar Options:
1. **📁 LOL Test (15 images)** - Paper ke main results
2. **📚 LOL Train (485 images)** - Additional validation
3. **💻 Browse Computer** - Apni images
4. **📤 Upload File** - Drag-drop
5. **📸 Camera** - Live capture

### Steps:
1. Image source select karo
2. Image choose karo
3. "✨ ENHANCE & GET COMPLETE RESULTS" click karo
4. Results copy karo paper ke liye!

---

## 🛑 WEBAPP BAND KARNA

### Method 1: Browser se
- Terminal me **Ctrl + C** dabao

### Method 2: Batch file se
- Terminal window close karo

---

## 📊 PAPER RESULTS COLLECT KARNA

### LOL Test Set (15 images):
1. Sidebar → "📁 LOL Test"
2. Har image enhance karo (1, 22, 23, 55, 79, 111, 146, 179, 493, 547, 665, 669, 748, 778, 780)
3. Har image ka PSNR/SSIM note karo
4. Average nikalo

### LOL Train Set (50 random images):
1. Sidebar → "📚 LOL Train"
2. Random 50 images choose karo
3. Results note karo
4. Average nikalo

---

## 📁 Files Location

### Important Files:
- **START_LLFORMER.bat** - Double-click to start
- **webapp.py** - Main application
- **datasets/LOL/test/** - 15 test images
- **datasets/LOL/train/** - 485 train images
- **checkpoints/LOL/models/model_bestPSNR.pth** - Pretrained model

### Results Saved:
- **pretrained_results/** - Earlier test results
- **comparisons/** - Comparison images

---

## 🐛 Common Issues

### "Module not found":
```powershell
.\.venv\Scripts\Activate.ps1
pip install <missing_module>
```

### "Port already in use":
- Pehla instance band karo (Ctrl+C)
- Ya different port use karo:
```powershell
streamlit run webapp.py --server.port 8502
```

### Browser nahi khula:
- Manually jao: http://localhost:8501

---

## 💡 Pro Tips

1. **Fast Results**: LOL Test images use karo (have ground truth)
2. **Visual Demo**: Real-world images upload karo
3. **Download Results**: Har enhanced image download kar sakte ho
4. **Metrics Table**: Copy-paste directly paper me

---

## 📝 Paper Writing

### Results Format:
```
Quantitative Results (LOL Test):
- Average PSNR: 28-32 dB
- Average SSIM: 0.85-0.90
- Processing Time: 60-70s

Additional Validation (LOL Train):
- PSNR: 25-30 dB
- Consistent performance
```

---

## ✅ Summary

**Quickest Way:**
1. Double-click **START_LLFORMER.bat**
2. Select images from sidebar
3. Click enhance
4. Copy results to paper!

**That's it!** 🎉

---

**Last Updated:** February 8, 2026  
**Status:** ✅ Ready for Publication

@echo off
echo ======================================
echo Hugging Face Space - File Preparation
echo ======================================
echo.

echo Opening important folders...
echo.

echo 1. Model file location (282 MB):
echo    %CD%\checkpoints\LOL\models
start explorer "%CD%\checkpoints\LOL\models"
timeout /t 2 >nul

echo.
echo 2. Dataset images (for demo):
echo    %CD%\datasets\LOL\test
start explorer "%CD%\datasets\LOL\test"
timeout /t 2 >nul

echo.
echo 3. Main project files:
start explorer "%CD%"

echo.
echo ======================================
echo Files to Upload to Hugging Face:
echo ======================================
echo.
echo REQUIRED FILES:
echo   [x] README_HF.md (rename to README.md)
echo   [x] app.py
echo   [x] webapp.py  
echo   [x] requirements.txt
echo   [x] packages.txt
echo   [x] .streamlit/config.toml
echo   [x] model/ (entire folder)
echo   [x] utils/ (entire folder)
echo   [x] transform/ (entire folder)
echo   [x] WT/ (entire folder)
echo   [x] warmup_scheduler/ (entire folder)
echo.
echo LARGE FILES (upload separately):
echo   [x] checkpoints/LOL/models/model_bestPSNR.pth (282 MB)
echo   [x] datasets/LOL/test/low/*.png (5-10 sample images)
echo   [x] datasets/LOL/test/high/*.png (5-10 ground truth)
echo.
echo DO NOT UPLOAD:
echo   [ ] .venv/ (virtual environment)
echo   [ ] .git/ (git files)
echo   [ ] __pycache__/ (cache files)
echo.
echo ======================================
echo Next Steps:
echo ======================================
echo 1. Go to: https://huggingface.co/new-space
echo 2. Create Space: llformer-demo (Streamlit SDK)
echo 3. Upload files via Files tab
echo 4. Upload model file (282 MB) to checkpoints/LOL/models/
echo 5. Wait for build (3-5 minutes)
echo 6. Test your Space!
echo.
echo Your Space URL will be:
echo https://huggingface.co/spaces/muhammad-adil/llformer-demo
echo.
echo Full guide: HUGGINGFACE_DEPLOYMENT.md
echo ======================================
pause

@echo off
echo ============================================
echo HUGGING FACE - SIMPLE DEPLOYMENT
echo ============================================
echo.

echo Step 1: Opening Hugging Face in browser...
start https://huggingface.co/new-space
timeout /t 3 >nul

echo.
echo ============================================
echo WHAT TO DO IN BROWSER:
echo ============================================
echo.
echo 1. Space name: llformer-demo
echo 2. SDK: Select "Gradio"  
echo 3. Template: Select "Blank"
echo 4. Hardware: CPU Basic (Free)
echo 5. Click "Create Space"
echo.
echo ============================================
echo.

pause

echo.
echo Step 2: Opening folders you need to upload...
echo.

echo Opening main project folder...
start explorer "%CD%"
timeout /t 1 >nul

echo.
echo Opening model folder (282 MB file)...
start explorer "%CD%\checkpoints\LOL\models"
timeout /t 1 >nul

echo.
echo ============================================
echo FILES TO UPLOAD (Drag and Drop):
echo ============================================
echo.
echo STEP 1 - Upload these files/folders:
echo   [1] app_gradio.py
echo   [2] requirements_gradio.txt  (RENAME to requirements.txt)
echo   [3] README_HF.md  (RENAME to README.md)
echo   [4] model/ folder
echo   [5] utils/ folder  
echo   [6] transform/ folder
echo   [7] WT/ folder
echo   [8] warmup_scheduler/ folder
echo.
echo STEP 2 - Upload model (LARGE 282 MB):
echo   [9] Create folder: checkpoints/LOL/models/
echo   [10] Upload: model_bestPSNR.pth (from opened folder)
echo.
echo STEP 3 - Upload sample images (OPTIONAL):
echo   [11] Create folder: datasets/LOL/test/low/
echo   [12] Upload 5-10 .png files from datasets\LOL\test\low\
echo   [13] Create folder: datasets/LOL/test/high/
echo   [14] Upload matching .png files from datasets\LOL\test\high\
echo.
echo ============================================
echo.
echo After uploading, wait 3-5 minutes for build!
echo Your app will be at:
echo https://huggingface.co/spaces/muhammad-adil/llformer-demo
echo.
echo ============================================
pause

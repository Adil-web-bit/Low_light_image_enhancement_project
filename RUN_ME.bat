@echo off
color 0A
echo ====================================================================
echo    LLFormer - Low-Light Image Enhancer
echo    Double-click this file to enhance any dark image!
echo ====================================================================
echo.
echo Starting...
echo.

cd /d "%~dp0"
".venv\Scripts\python.exe" enhance_image.py

pause

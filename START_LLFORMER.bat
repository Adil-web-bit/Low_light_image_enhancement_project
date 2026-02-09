@echo off
echo ========================================
echo    LLFormer - Low Light Enhancement
echo    Starting Webapp...
echo ========================================
echo.

cd /d "%~dp0"

echo Loading Python environment...
call ".venv\Scripts\activate.bat"

echo Starting Streamlit webapp...
echo.
echo Webapp will open at: http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python -m streamlit run webapp.py

pause

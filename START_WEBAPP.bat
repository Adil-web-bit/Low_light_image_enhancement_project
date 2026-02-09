@echo off
color 0A
echo ====================================================================
echo    🌟 LLFormer Web Interface
echo    Starting interactive webpage...
echo ====================================================================
echo.
echo Opening browser in 5 seconds...
echo Press Ctrl+C to stop the server
echo.

cd /d "%~dp0"
".venv\Scripts\python.exe" -m streamlit run webapp.py

pause

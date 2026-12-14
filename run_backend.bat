@echo off
echo ====================================================
echo Starting EduAI Ethiopia Backend Server (Port 8000)...
echo ====================================================
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" run_server.py
) else (
    python run_server.py
)
pause

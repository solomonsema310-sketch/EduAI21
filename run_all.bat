@echo off
title EduAI Ethiopia 21 - Master Launcher
cls
echo ======================================================================
echo             EduAI Ethiopia 21 - Master Launcher
echo ======================================================================
echo.
echo   [1] Run Full Health Check (check_all.py - 7 Quality Checks)
echo   [2] Start FastAPI Backend Server (Port 8000)
echo   [3] Start Frontend App (Expo / React Native / Web)
echo   [4] Seed Ethiopian Curriculum (Grade 8 - Grade 12)
echo   [5] Run Backend Pytest Suite
echo   [0] Exit
echo.
echo ======================================================================
set /p choice="Select an option (0-5): "

if "%choice%"=="1" (
    cls
    echo Running Comprehensive Health Check...
    call .venv\Scripts\python.exe check_all.py
    pause
    goto end
)

if "%choice%"=="2" (
    cls
    echo Starting FastAPI Backend Server on http://127.0.0.1:8000 ...
    call run_backend.bat
    goto end
)

if "%choice%"=="3" (
    cls
    echo Starting Frontend App...
    call run_frontend.bat
    goto end
)

if "%choice%"=="4" (
    cls
    echo Seeding Ethiopian Curriculum to SQLite Database...
    call .venv\Scripts\python.exe eduaI_ethiopia\seed_curriculum.py
    pause
    goto end
)

if "%choice%"=="5" (
    cls
    echo Running Pytest Suite...
    cd eduaI_ethiopia
    call ..\.venv\Scripts\pytest.exe tests -v
    cd ..
    pause
    goto end
)

if "%choice%"=="0" exit

:end

@echo off
title EduAI Ethiopia - Frontend Launcher
cls
echo ====================================================
echo Starting EduAI Mobile Frontend (Expo / MyFirstApp)...
echo ====================================================
echo.
cd /d "%~dp0MyFirstApp"

call npx expo start
pause

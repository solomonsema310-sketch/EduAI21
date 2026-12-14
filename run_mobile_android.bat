@echo off
title EduAI Ethiopia - Mobile Android Launcher
cls
echo ======================================================================
echo           EduAI Ethiopia - Starting Mobile Android App
echo ======================================================================
echo.

:: Detect current active local Wi-Fi IPv4 address
for /f "tokens=*" %%i in ('powershell -NoProfile -Command "(Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -notlike '127.*' -and $_.IPAddress -notlike '169.254.*' } | Select-Object -First 1).IPAddress"') do set LOCAL_IP=%%i

if "%LOCAL_IP%"=="" set LOCAL_IP=127.0.0.1

echo [1] Detected Local Wi-Fi IP: %LOCAL_IP%
echo [2] Updating MyFirstApp\.env with EXPO_PUBLIC_API_URL=http://%LOCAL_IP%:8000/api/v1
(
  echo # Auto-configured API URL for physical Android phone on Wi-Fi and emulator
  echo EXPO_PUBLIC_API_URL=http://%LOCAL_IP%:8000/api/v1
) > "%~dp0MyFirstApp\.env"

echo [3] Backend API Target: http://%LOCAL_IP%:8000/api/v1
echo [4] Starting Expo Server for Android...
echo.
echo ----------------------------------------------------------------------
echo  TWO EASY WAYS TO RUN ON ANDROID:
echo.
echo  OPTION 1: On your physical Android Phone (Best Experience)
echo     1. Download "Expo Go" from Google Play Store on your Android phone
echo     2. Ensure your phone is connected to the same Wi-Fi network (%LOCAL_IP%)
echo     3. Scan the QR code shown below using the Expo Go app!
echo.
echo  OPTION 2: On your PC Browser with Mobile View
echo     1. Press 'w' in this terminal to open in your browser
echo     2. Press F12 in your browser and click "Toggle Device Toolbar"
echo        (Ctrl+Shift+M) to view it as an Android phone!
echo ----------------------------------------------------------------------
echo.

cd /d "%~dp0MyFirstApp"
call npx expo start
pause

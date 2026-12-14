@echo off
title EduAI Ethiopia - EAS Android Build
cls
echo ======================================================================
echo           EduAI Ethiopia - EAS Android Build Helper
echo ======================================================================
echo.
echo  [1] Build Installable Android APK (Standalone .apk file)
echo  [2] Configure EAS Build (eas build:configure)
echo  [3] Build Production Android Bundle (.aab for Google Play)
echo  [0] Exit
echo.
echo ======================================================================
set /p choice="Select an option (0-3): "

if "%choice%"=="1" (
    cls
    echo Starting EAS Build for Android APK...
    cd /d "%~dp0MyFirstApp"
    call npx eas build -p android --profile preview
    pause
    goto end
)

if "%choice%"=="2" (
    cls
    echo Configuring EAS...
    cd /d "%~dp0MyFirstApp"
    call npx eas build:configure
    pause
    goto end
)

if "%choice%"=="3" (
    cls
    echo Starting Production EAS Build for Android (.aab)...
    cd /d "%~dp0MyFirstApp"
    call npx eas build -p android --profile production
    pause
    goto end
)

if "%choice%"=="0" exit

:end

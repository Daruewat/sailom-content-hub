@echo off
chcp 65001 >nul
title Sailom Clip - keep this window open
cd /d "%~dp0"
set PYTHONUTF8=1
if not exist "env\Scripts\python.exe" (echo Run 1-install.bat first & pause & exit /b 1)
:run
"env\Scripts\python.exe" studio\hub.py
echo.
echo Stopped. Press any key to start again, or close this window.
pause >nul
goto run

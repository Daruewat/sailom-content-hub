@echo off
chcp 65001 >nul
title Sailom Clip - keep this window open
cd /d "%~dp0"
set PYTHONUTF8=1
if not exist "env\Scripts\python.exe" (echo Run 1-install.bat first & pause & exit /b 1)
:run
"env\Scripts\python.exe" studio\hub.py
if %errorlevel%==3 exit /b 3
echo.
echo Stopped. Starting again in 15 seconds. Close this window to quit.
ping -n 16 127.0.0.1 >nul
goto run

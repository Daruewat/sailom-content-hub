@echo off
chcp 65001 >nul
title Clip Maker
cd /d "%~dp0"
set PYTHONUTF8=1
if not exist "env\Scripts\python.exe" (echo Run 1-install.bat first & if not defined CI pause & exit /b 1)
"env\Scripts\python.exe" make.py %*
set E=%errorlevel%
if not defined CI pause
exit /b %E%

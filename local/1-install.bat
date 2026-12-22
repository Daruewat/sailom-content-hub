@echo off
chcp 65001 >nul
title Clip Maker - install
cd /d "%~dp0"
set PYTHONUTF8=1
set UV_LINK_MODE=copy
set "UV_INSTALL_DIR=%~dp0tools"
set "UV_NO_MODIFY_PATH=1"
set "UV_PYTHON_INSTALL_DIR=%~dp0tools\python"
set "UV_CACHE_DIR=%~dp0tools\cache"
if not exist "tools\uv.exe" powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://astral.sh/uv/install.ps1 | iex"
if not exist "tools\uv.exe" goto fail
if not exist "env\Scripts\python.exe" "tools\uv.exe" venv env --python 3.12 --python-preference only-managed
if errorlevel 1 goto fail
"tools\uv.exe" pip install --python "env\Scripts\python.exe" -r requirements.txt
if errorlevel 1 goto fail
"env\Scripts\python.exe" make.py setup
if errorlevel 1 goto fail
echo.
echo === OK ===
if not defined CI pause
exit /b 0
:fail
echo.
echo === ERROR: send a screenshot of this window to Claude ===
if not defined CI pause
exit /b 1

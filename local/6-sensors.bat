@echo off
powershell -NoProfile -Command "Start-Process powershell -Verb RunAs -ArgumentList '-NoProfile -ExecutionPolicy Bypass -File \"%~dp0tools\sensors\setup.ps1\"'"
if errorlevel 1 (echo Not installed. Run again and press Yes. & pause)

@echo off
cd /d "%~dp0"
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Startup')+'\SailomClip.lnk'); $s.TargetPath='%~dp0studio\boot.bat'; $s.WorkingDirectory='%~dp0'; $s.WindowStyle=7; $s.Save()"
if errorlevel 1 (echo ERROR & pause & exit /b 1)
powercfg /change standby-timeout-ac 0
powercfg /change hibernate-timeout-ac 0
powercfg /change monitor-timeout-ac 10
if errorlevel 1 (echo Sleep setting not changed) else (echo OK - Sailom Clip will start with Windows. To undo: Win+R, shell:startup, delete SailomClip)
pause

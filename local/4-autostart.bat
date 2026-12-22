@echo off
cd /d "%~dp0"
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Startup')+'\SailomClip.lnk'); $s.TargetPath='%~dp03-start.bat'; $s.WorkingDirectory='%~dp0'; $s.WindowStyle=7; $s.Save()"
if errorlevel 1 (echo ERROR) else (echo OK - Sailom Clip will start with Windows. To undo: Win+R, shell:startup, delete SailomClip)
pause

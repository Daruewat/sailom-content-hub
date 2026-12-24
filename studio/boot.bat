@echo off
cd /d "%~dp0.."
start "" /min cmd /c 3-start.bat
ping -n 26 127.0.0.1 >nul
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon" /v AutoAdminLogon 2>nul | findstr /r /c:"REG_SZ *1" >nul && rundll32.exe user32.dll,LockWorkStation

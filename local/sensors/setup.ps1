# Installs LibreHardwareMonitor 0.9.6 (official GitHub release) for reading CPU heat, fans and power. Needs administrator.
$ErrorActionPreference='Stop'
try {
  $zip=Join-Path $PSScriptRoot 'LibreHardwareMonitor.zip'
  $want='086D9F1B5A99E643EDC2CFAAAC16051685B551E4C5AC0B32A57C58C0E529C001'
  if((Get-FileHash $zip -Algorithm SHA256).Hash -ne $want){ throw 'The zip file is damaged. Tell Claude.' }
  $dir=Join-Path $env:ProgramFiles 'LibreHardwareMonitor'
  Get-Process LibreHardwareMonitor -ErrorAction SilentlyContinue | Stop-Process -Force
  Start-Sleep 1
  Expand-Archive $zip $dir -Force
  $cfg='<?xml version="1.0" encoding="utf-8"?><configuration><appSettings><add key="runWebServerMenuItem" value="true" /><add key="listenerPort" value="8085" /><add key="startMinMenuItem" value="true" /><add key="minTrayMenuItem" value="true" /></appSettings></configuration>'
  Set-Content (Join-Path $dir 'LibreHardwareMonitor.config') $cfg -Encoding UTF8
  # Only this PC may read the numbers: block port 8085 from the network
  Get-NetFirewallRule -DisplayName 'Sailom sensors (block 8085)' -ErrorAction SilentlyContinue | Remove-NetFirewallRule
  New-NetFirewallRule -DisplayName 'Sailom sensors (block 8085)' -Direction Inbound -Action Block -Protocol TCP -LocalPort 8085 | Out-Null
  $me=[Security.Principal.WindowsIdentity]::GetCurrent().Name
  $a=New-ScheduledTaskAction -Execute (Join-Path $dir 'LibreHardwareMonitor.exe') -WorkingDirectory $dir
  $t=New-ScheduledTaskTrigger -AtLogOn -User $me
  $s=New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -ExecutionTimeLimit ([TimeSpan]::Zero)
  $p=New-ScheduledTaskPrincipal -UserId $me -LogonType Interactive -RunLevel Highest
  Register-ScheduledTask 'LibreHardwareMonitor' -Action $a -Trigger $t -Settings $s -Principal $p -Force | Out-Null
  Start-ScheduledTask 'LibreHardwareMonitor'
  Write-Host ''
  Write-Host 'If a box asks to install PawnIO, press OK. Waiting for the sensors...'
  $ok=$false
  foreach($i in 1..60){ Start-Sleep 3; try{ $r=Invoke-WebRequest 'http://127.0.0.1:8085/data.json' -UseBasicParsing -TimeoutSec 3; if($r.Content -match 'Tctl'){ $ok=$true; break } }catch{} }
  if($ok){ Write-Host 'OK - sensors are working. They show on the web in 5-10 minutes.' -ForegroundColor Green } else { Write-Host 'Installed, but no CPU temperature yet. Restart the PC, or send Claude a photo of this window.' -ForegroundColor Yellow }
} catch { Write-Host "ERROR: $($_.Exception.Message)" -ForegroundColor Red }
Read-Host 'Press Enter to close'

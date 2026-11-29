@echo off
rem Stops the running CubeMind (only CubeMind) and starts it again on the current code.
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and $_.CommandLine -like '*cubemind_app.launcher*' -and $_.Name -ne 'powershell.exe' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"
timeout /t 2 /nobreak >nul
start "CubeMind" cmd /c "%~dp0START_CUBEMIND.bat"

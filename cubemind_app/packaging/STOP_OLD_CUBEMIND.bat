@echo off
rem Stops the OLD CubeMind loops (learn loop, grading loop, Janus ladder, Node 1) so they stop competing with the new CubeMind_App.
rem Does NOT touch: the new CubeMind_App, the AEGIS PC runner, the Weave data pool, Ollama.
echo stop> "%USERPROFILE%\Desktop\Neural Net\node1\node1_data\STOP.flag"
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -and ($_.CommandLine -like '*mindmem.learn_loop*' -or $_.CommandLine -like '*evalsuite.gradeloop*' -or $_.CommandLine -like '*janus.autorun*' -or $_.CommandLine -like '*node1.py*') -and ($_.CommandLine -notlike '*cubemind_app*') -and ($_.Name -ne 'powershell.exe') } | ForEach-Object { Write-Output ('stopping ' + $_.ProcessId + '  ' + $_.CommandLine.Substring(0, [Math]::Min(90, $_.CommandLine.Length))); Stop-Process -Id $_.ProcessId -Force }" > "%~dp0data\stop_old.log" 2>&1
type "%~dp0data\stop_old.log"
echo done >> "%~dp0data\stop_old.log"
echo.
echo Old CubeMind loops stopped. The watchdog no longer restarts them.
timeout /t 8

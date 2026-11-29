@echo off
rem Starts CubeMind: the numbers loop, the on-call models and the page. Close this window to stop it.
cd /d "%~dp0"
set CUBEMIND_HOME=%~dp0data
title CubeMind
:run
python -m cubemind_app.launcher
if errorlevel 3 if not errorlevel 4 (echo Restarting on the new version... & goto run)
pause

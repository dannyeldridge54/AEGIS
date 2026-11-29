@echo off
rem Starts CubeMind: the numbers loop, the on-call models and the page. Close this window to stop it.
cd /d "%~dp0"
set CUBEMIND_HOME=%~dp0data
title CubeMind
python -m cubemind_app.launcher
pause

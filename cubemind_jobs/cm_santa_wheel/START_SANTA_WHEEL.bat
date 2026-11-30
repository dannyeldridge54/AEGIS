@echo off
rem Runs the Santa 2026 wheel engine on this PC (resumes from out\best_wheel.csv). Close the window to stop.
cd /d "%~dp0"
title Santa wheel
:loop
python run.py
echo Run finished; starting the next one in 10 seconds (close this window to stop).
timeout /t 10 /nobreak >nul
goto loop

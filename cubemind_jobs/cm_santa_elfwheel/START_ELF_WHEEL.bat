@echo off
rem Santa 2026 elf wheel on this PC (resumes from out\best_elf.csv). Close the window to stop.
cd /d "%~dp0"
title Santa elf wheel
:loop
python run.py
echo Run finished; next one in 10 seconds (close this window to stop).
timeout /t 10 /nobreak >nul
goto loop

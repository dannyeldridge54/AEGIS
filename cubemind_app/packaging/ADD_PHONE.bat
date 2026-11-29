@echo off
rem Prints a one-time token for the phone. Type it into the CubeMind page on the phone.
cd /d "%~dp0\..\.."
python -m cubemind_app.devices add phone
pause

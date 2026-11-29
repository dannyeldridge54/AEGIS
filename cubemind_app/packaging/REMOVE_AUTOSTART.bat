@echo off
rem Stops CubeMind from starting with Windows.
del "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\CubeMind.bat" 2>nul
echo CubeMind will no longer start with Windows.
timeout /t 6

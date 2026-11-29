@echo off
rem Makes CubeMind start by itself when you sign in to Windows. Undo with REMOVE_AUTOSTART.bat.
set S=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\CubeMind.bat
(echo @echo off
 echo start "CubeMind" /min cmd /c "%~dp0START_CUBEMIND.bat")>"%S%"
echo CubeMind will now start with Windows.
echo Entry written to: %S%
timeout /t 6

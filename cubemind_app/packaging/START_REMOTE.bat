@echo off
rem Makes the CubeMind page reachable from your own phone over Tailscale (private; never public).
rem Needs Tailscale installed and signed in on this PC and on the phone.
cd /d "%~dp0"
set /p PORT=<data\port.txt
echo Sharing http://127.0.0.1:%PORT% on your private Tailscale network...
tailscale serve --bg http://127.0.0.1:%PORT%
echo.
tailscale serve status
echo.
echo Your Tailscale sign-in name (put it in data\config.json under tailscale_logins):
tailscale status --self --json | findstr /i "LoginName"
pause

@echo off
rem Downloads the official Tailscale installer (version 1.104.7, 64-bit) from pkgs.tailscale.com, checks its checksum, and starts it.
rem Windows will ask you to allow the install. After it finishes: click the Tailscale icon near the clock and sign in.
cd /d "%~dp0"
set F=tailscale-setup-1.104.7-amd64.msi
set L=%~dp0data\tailscale_install.log
echo %DATE% %TIME% start > "%L%"
curl -L --fail -o "%TEMP%\%F%" https://pkgs.tailscale.com/stable/%F%
if errorlevel 1 (echo download failed >> "%L%" & echo Download failed. & pause & exit /b 1)
for %%A in ("%TEMP%\%F%") do echo downloaded %%~zA bytes >> "%L%"
curl -L --fail -s -o "%TEMP%\%F%.sha256" https://pkgs.tailscale.com/stable/%F%.sha256
if errorlevel 1 (echo checksum file download failed >> "%L%" & echo Could not get the checksum. Not installing. & pause & exit /b 1)
for /f "tokens=1" %%h in (%TEMP%\%F%.sha256) do set WANT=%%h
certutil -hashfile "%TEMP%\%F%" SHA256 > "%TEMP%\ts_hash.txt"
findstr /i "%WANT%" "%TEMP%\ts_hash.txt" >nul
if errorlevel 1 (echo CHECKSUM MISMATCH - not installed >> "%L%" & echo The checksum does not match. Not installing. & pause & exit /b 1)
echo checksum ok %WANT% >> "%L%"
echo Checksum matches. Starting the installer - Windows will ask you to allow it.
echo installer started >> "%L%"
msiexec /i "%TEMP%\%F%"
echo installer exited with %ERRORLEVEL% >> "%L%"
echo.
echo When Tailscale is installed: click its icon near the clock, choose Log in, and sign in. Then run START_REMOTE.bat.
pause

@echo off
rem Builds CubeMind.exe on this PC. Run from the repository root (the folder that contains cubemind_app).
rem It installs ONE build tool (PyInstaller) into a private folder next to the build, runs the tests, then builds. Nothing is changed in Windows.
setlocal
cd /d "%~dp0\..\.."
python --version || (echo Python 3.10 or newer is needed. & pause & exit /b 1)
python -m venv build_env || (pause & exit /b 1)
call build_env\Scripts\activate.bat
python -m pip install --quiet pyinstaller pytest || (echo Could not install the build tool. & pause & exit /b 1)
python -m pytest cubemind_app\tests -q -p no:cacheprovider --basetemp=build_env\test_tmp || (echo TESTS FAILED - not building. & pause & exit /b 1)
pyinstaller cubemind_app\packaging\cubemind.spec --noconfirm || (pause & exit /b 1)
echo.
echo Done. The program is in:  %cd%\dist\CubeMind\CubeMind.exe
echo Its data lives in:        %LOCALAPPDATA%\CubeMind
pause

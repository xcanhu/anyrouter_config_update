@echo off
echo ========================================
echo Config Updater - Building EXE
echo ========================================
echo.

REM Check if pyinstaller is installed
python -c "import pyinstaller" 2>nul
if errorlevel 1 (
    echo [1/3] Installing PyInstaller...
    pip install pyinstaller
    echo.
) else (
    echo [OK] PyInstaller is installed
    echo.
)

echo [2/3] Building executable...
echo.

REM Build command
pyinstaller --onefile --windowed --name="ConfigUpdater" --add-data "options.json;." --noconsole config_gui.py

if errorlevel 1 (
    echo.
    echo [ERROR] Build failed!
    pause
    exit /b 1
)

echo.
echo [3/3] Cleaning up...
rmdir /s /q build 2>nul
del /q "ConfigUpdater.spec" 2>nul

echo.
echo ========================================
echo [OK] Build completed!
echo ========================================
echo.
echo EXE location: dist\ConfigUpdater.exe
echo.
echo Usage:
echo 1. Put options.json and config.json in the same folder as exe
echo 2. Double click the exe file
echo 3. Select config and update
echo.
pause

@echo off
REM Windows Setup Script for Mental Health AI Project
REM This script helps set up the project on Windows

echo ============================================================
echo Mental Health AI - Windows Setup Script
echo ============================================================
echo.

REM Check if Python is installed
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Python is installed
    python --version
    python -c "import sys; v=sys.version_info; exit(0 if v.major==3 and 8<=v.minor<=12 else 1)" >nul 2>&1
    if %errorlevel% neq 0 (
        echo.
        echo [WARNING] Python version may not be fully compatible with TensorFlow
        echo TensorFlow officially supports Python 3.8-3.12
        echo Current version might work with TensorFlow 2.16+ or nightly builds
        echo.
        echo Press any key to continue anyway, or Ctrl+C to cancel and install Python 3.11/3.12
        pause >nul
    )
    goto :check_pip
)

echo [ERROR] Python is not installed or not in PATH
echo.
echo Trying alternative: py launcher...
py --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Python launcher (py) is available
    py --version
    echo.
    echo NOTE: You can use 'py' instead of 'python' for all commands
    echo Example: py -m pip install -r requirements.txt
    set USE_PY=1
    goto :check_pip
)

echo.
echo ============================================================
echo PYTHON NOT FOUND
echo ============================================================
echo.
echo Please install Python first:
echo 1. Download from: https://www.python.org/downloads/
echo 2. During installation, check "Add Python to PATH"
echo 3. Restart Command Prompt after installation
echo.
echo See INSTALL_PYTHON.md for detailed instructions
echo.
pause
exit /b 1

:check_pip
echo.
echo Checking pip installation...
if defined USE_PY (
    py -m pip --version >nul 2>&1
    if %errorlevel% equ 0 (
        echo [OK] pip is available
        goto :install_deps
    )
) else (
    pip --version >nul 2>&1
    if %errorlevel% equ 0 (
        echo [OK] pip is available
        goto :install_deps
    )
)

echo [ERROR] pip is not available
echo Installing pip...
if defined USE_PY (
    py -m ensurepip --upgrade
) else (
    python -m ensurepip --upgrade
)
goto :install_deps

:install_deps
echo.
echo ============================================================
echo Installing Dependencies
echo ============================================================
echo.
echo This may take several minutes...
echo.

if defined USE_PY (
    py -m pip install --upgrade pip
    py -m pip install -r requirements.txt
) else (
    python -m pip install --upgrade pip
    pip install -r requirements.txt
)

if %errorlevel% equ 0 (
    echo.
    echo [OK] Dependencies installed successfully!
) else (
    echo.
    echo [ERROR] Failed to install dependencies
    echo Please check the error messages above
    pause
    exit /b 1
)

:check_datasets
echo.
echo ============================================================
echo Checking Datasets
echo ============================================================
echo.

if exist "archive (2)\data_to_be_cleansed.csv" (
    echo [OK] Archive (2) - Text data found
) else (
    echo [WARNING] Archive (2) - Text data not found
)

if exist "archive (3)" (
    echo [OK] Archive (3) - Audio data folder found
) else (
    echo [WARNING] Archive (3) - Audio data folder not found
)

if exist "archive (4)" (
    echo [OK] Archive (4) - Image data folder found
) else (
    echo [WARNING] Archive (4) - Image data folder not found
)

:finish
echo.
echo ============================================================
echo Setup Complete!
echo ============================================================
echo.
echo Next steps:
echo 1. Verify setup: python check_setup.py
echo 2. Test datasets: python test_datasets.py
echo 3. Train models: python mental_health_ai\train.py --model all
echo.
if defined USE_PY (
    echo NOTE: Use 'py' instead of 'python' if needed
    echo Example: py check_setup.py
)
echo.
pause



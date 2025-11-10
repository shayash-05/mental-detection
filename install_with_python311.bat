@echo off
REM Setup script for Python 3.11/3.12 (recommended for TensorFlow compatibility)

echo ============================================================
echo Mental Health AI - Setup with Python 3.11/3.12
echo ============================================================
echo.
echo This script uses Python 3.11 or 3.12 for better TensorFlow compatibility
echo.

REM Check for Python 3.11
py -3.11 --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Python 3.11 found
    set PYTHON_CMD=py -3.11
    goto :install
)

REM Check for Python 3.12
py -3.12 --version >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Python 3.12 found
    set PYTHON_CMD=py -3.12
    goto :install
)

echo [ERROR] Python 3.11 or 3.12 not found
echo.
echo Please install Python 3.11 or 3.12:
echo.
echo Python 3.11: https://www.python.org/downloads/release/python-3110/
echo Python 3.12: https://www.python.org/downloads/release/python-3120/
echo.
echo During installation, check "Add Python to PATH"
echo.
pause
exit /b 1

:install
echo.
echo Using: %PYTHON_CMD%
%PYTHON_CMD% --version
echo.

echo ============================================================
echo Installing Dependencies
echo ============================================================
echo.

%PYTHON_CMD% -m pip install --upgrade pip
%PYTHON_CMD% -m pip install -r requirements.txt

if %errorlevel% equ 0 (
    echo.
    echo [OK] Dependencies installed successfully!
    echo.
    echo ============================================================
    echo Setup Complete!
    echo ============================================================
    echo.
    echo Next steps:
    echo 1. Verify setup: %PYTHON_CMD% check_setup.py
    echo 2. Test datasets: %PYTHON_CMD% test_datasets.py
    echo 3. Train models: %PYTHON_CMD% mental_health_ai\train.py --model all
    echo 4. Start web app: %PYTHON_CMD% mental_health_ai\web_app\app.py
    echo.
    echo Note: Use '%PYTHON_CMD%' instead of 'python' for all commands
    echo.
    echo For detailed instructions, see: AFTER_SETUP.md
    echo For quick reference, see: NEXT_STEPS.txt
    echo.
) else (
    echo.
    echo [ERROR] Failed to install dependencies
    echo Please check the error messages above
)

pause



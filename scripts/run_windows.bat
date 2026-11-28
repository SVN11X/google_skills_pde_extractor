@echo off
REM Usage: scripts\run_windows.bat [setup|crawl|recover|deep-rise|transcribe|audit|build-ai|package|multi-path|all] [options]
setlocal enabledelayedexpansion
cd /d "%~dp0.."

set "VENV_PY=.venv\Scripts\python.exe"
if not exist "%VENV_PY%" (
    echo [INFO] Creating local virtual environment .venv...
    where py >nul 2>nul
    if %errorlevel%==0 (
        py -3 -m venv .venv
    ) else (
        python -m venv .venv
    )
    if errorlevel 1 (
        echo [ERROR] Python 3.11+ is required.
        exit /b 1
    )
    "%VENV_PY%" -m pip install --upgrade pip
    "%VENV_PY%" -m pip install -r requirements.txt
    if errorlevel 1 exit /b 1
    "%VENV_PY%" -m playwright install chromium
    if errorlevel 1 exit /b 1
)

if "%~1"=="" (
    "%VENV_PY%" -u src\cli.py --help
    exit /b %errorlevel%
)

"%VENV_PY%" -u src\cli.py %*
exit /b %errorlevel%

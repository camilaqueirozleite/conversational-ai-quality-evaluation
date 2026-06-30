@echo off
setlocal
cd /d "%~dp0"

set "BUNDLED_PYTHON=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"

if exist "%BUNDLED_PYTHON%" (
    set "PYTHON=%BUNDLED_PYTHON%"
) else (
    where py >nul 2>&1
    if not errorlevel 1 (
        set "PYTHON=py"
    ) else (
        set "PYTHON=python"
    )
)

"%PYTHON%" --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python 3 was not found. Install Python or add it to PATH.
    exit /b 1
)

call "%PYTHON%" src\analyze_evaluations.py --check
if errorlevel 1 exit /b %errorlevel%

call "%PYTHON%" src\analyze_evaluations.py
if errorlevel 1 exit /b %errorlevel%

call "%PYTHON%" -m unittest discover -s tests -v
exit /b %errorlevel%

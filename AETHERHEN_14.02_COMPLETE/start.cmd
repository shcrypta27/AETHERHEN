@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if not errorlevel 1 (
    py host.py %*
    goto :end
)

where python >nul 2>nul
if not errorlevel 1 (
    python host.py %*
    goto :end
)

echo.
echo Python 3 was not found.
echo Install Python 3 for Windows, then run start.cmd again.
echo https://www.python.org/downloads/windows/
echo.
pause
exit /b 1

:end
pause

@echo off
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
  py -3 serve.py
) else (
  where python >nul 2>nul
  if errorlevel 1 (
    echo Install Python 3 from https://www.python.org/downloads/windows/ and reopen this launcher.
  ) else (
    python serve.py
  )
)
pause

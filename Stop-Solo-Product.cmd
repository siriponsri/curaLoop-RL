@echo off
setlocal
cd /d "%~dp0"
".venv\Scripts\python.exe" "scripts\solo_product.py" stop
if errorlevel 1 (
  echo Finish or cancel the analysis, then stop the AI assistant in the app before closing.
  pause
)

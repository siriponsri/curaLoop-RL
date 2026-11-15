@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing. Follow docs/08_agent_rd/SOLO_PRODUCT_QUICKSTART_EN_TH.md
  pause
  exit /b 1
)
".venv\Scripts\python.exe" "scripts\solo_product.py" start --open
if errorlevel 1 pause

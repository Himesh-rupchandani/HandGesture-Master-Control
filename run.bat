@echo off
setlocal
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  py -3 -m venv .venv
)
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
npm install
start "HandGesture API" cmd /k "python -m uvicorn backend.api:app --host 127.0.0.1 --port 8765"
timeout /t 2 >nul
npm run dev

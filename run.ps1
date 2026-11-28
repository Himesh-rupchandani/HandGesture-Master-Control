$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (-not (Test-Path ".venv\Scripts\python.exe")) { py -3 -m venv .venv }
& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
npm install
Start-Process powershell -ArgumentList "-NoExit", "-Command", "& '$PWD\.venv\Scripts\python.exe' -m uvicorn backend.api:app --host 127.0.0.1 --port 8765"
Start-Sleep -Seconds 2
npm run dev

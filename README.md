# HandGesture Master Control

A webcam-based hand-gesture dashboard with MediaPipe tracking and a local Python API for controlling the host computer's system volume and screen brightness.

## Frontend/backend connection

- Frontend: Vite dashboard at `http://127.0.0.1:3000`.
- Computer vision: MediaPipe Tasks Vision runs in the browser and reads the webcam locally.
- Backend: FastAPI at `http://127.0.0.1:8765`.
- Bridge: Vite proxies browser requests from `/api/*` to the local FastAPI service.
- System volume: existing `src/volume_control.py` controller.
- Screen brightness: existing `src/brightness_control.py` controller, where the display/driver supports it.

API endpoints:
- `GET /api/status` — current system levels and hardware capability.
- `POST /api/volume` with JSON `{"value": 0..100}` — set system volume.
- `POST /api/brightness` with JSON `{"value": 0..100}` — set screen brightness.

The webcam stream stays in the browser; frames are not uploaded to the API.

## Requirements

- Python 3.10+
- Node.js 20+
- A webcam and a modern browser (camera access requires localhost or HTTPS).
- A supported OS audio device and display brightness interface.

## Quick start (Windows)

Double-click `run.bat`, or run in PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\run.ps1
```

The scripts create a Python virtual environment, install dependencies, start the local API, and launch Vite.

## Manual start

Terminal 1 — Python backend:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn backend.api:app --host 127.0.0.1 --port 8765
```

Terminal 2 — frontend:

```bash
npm install
npm run dev
```

Open **http://127.0.0.1:3000**, allow webcam access, and click **Start Camera**.

## Production build

```bash
npm run build
```

After building, run the local API from the repository root. FastAPI serves the generated `dist/` frontend on **http://127.0.0.1:8765** when that folder exists.

## Gesture mapping

| Gesture | Action |
|---|---|
| Pinch | Decrease system volume |
| Spread | Increase system volume |
| Fist | Mute / unmute |
| Open palm | Adjust brightness by moving the palm vertically |

## Platform notes

- Run this application on the computer whose hardware you want to control. A cloud deployment cannot directly control a visitor's local system volume or brightness.
- Brightness is hardware/driver dependent. External monitors and some systems do not expose software brightness control; the dashboard reports this as unsupported.
- The backend binds to loopback (`127.0.0.1`) and is not intended to be exposed publicly.
- MediaPipe's JavaScript package and hand-landmarker model load from official CDN endpoints at runtime; internet access is needed on first use.

## Existing Python desktop controller

The original OpenCV controller remains available:

```bash
python src/master_control.py
```

## Author

**Himesh Rupchandani** · [GitHub](https://github.com/Himesh-rupchandani)

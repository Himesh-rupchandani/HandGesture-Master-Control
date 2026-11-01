# HandGesture Master Control

A Python computer-vision project that uses webcam hand tracking to control **system volume and screen brightness with gestures**.

The application tracks up to two hands with MediaPipe and OpenCV:

- **Right hand:** pinch or spread thumb and index finger to adjust system volume.
- **Left hand:** pinch or spread thumb and index finger to adjust screen brightness.
- **Window controls:** resize the camera window with the mouse or use keyboard shortcuts.
- **Fallback mode:** the application includes a simulated hand-frame path when a webcam cannot be opened.

## Features

- 21-landmark hand tracking with MediaPipe Hands.
- Two-hand gesture control in one camera application.
- Volume control through platform-specific audio interfaces.
- Brightness control through `screen-brightness-control`, where supported by the device and display.
- Resizable camera window and fullscreen mode.
- Cyberpunk-inspired visual theme.

## Tech stack

- Python
- OpenCV
- MediaPipe
- NumPy
- PyCaw and comtypes (Windows audio support)
- screen-brightness-control
- PyAutoGUI

## Requirements

- Python 3.10 or newer.
- A webcam for live hand tracking.
- A supported operating system and display/audio configuration for system-level controls.

**Compatibility note:** volume and brightness control depend on the operating system, installed utilities, hardware, and display drivers. External monitors may not expose software brightness control. The application includes a simulated hand-frame path for exploring the interface when a webcam cannot be opened.

## Installation

Clone the repository:

```bash
git clone https://github.com/Himesh-rupchandani/HandGesture-Master-Control.git
cd HandGesture-Master-Control
```

Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run

From the repository root:

```bash
python src/master_control.py
```

To try a different camera index, pass it as the first argument:

```bash
python src/master_control.py 1
```

## Window shortcuts

| Key | Action |
|---|---|
| `1` | Compact window (640 × 360) |
| `2` | Medium window (960 × 540) |
| `3` | Large window (1280 × 720) |
| `F` | Toggle fullscreen |

You can also resize the window by dragging its edges or corners.

## How it works

```text
Webcam frame
    ↓
OpenCV frame processing
    ↓
MediaPipe hand landmark detection
    ↓
Identify left and right hands
    ↓
Measure thumb-to-index finger distance
    ├── Right hand → system volume
    └── Left hand  → screen brightness
    ↓
Render the updated camera window
```

## Project structure

```text
HandGesture-Master-Control/
├── src/
│   ├── hand_tracker.py
│   ├── volume_control.py
│   ├── brightness_control.py
│   └── master_control.py
├── assets/
├── docs/
├── requirements.txt
└── README.md
```

## Troubleshooting

- **Camera does not open:** close other applications using the webcam, check camera permissions, or try another camera index.
- **Brightness does not change:** confirm that the display exposes software brightness controls and that the operating system/driver is supported.
- **Volume control does not work:** check the platform-specific audio utility and system permissions.
- **Hand tracking is unstable:** improve lighting, keep both hands visible, and avoid placing a bright light directly behind you.

## Author

**Himesh Rupchandani**  
CSE (AI & Data Science), Marwadi University

[GitHub](https://github.com/Himesh-rupchandani) · [LinkedIn](https://www.linkedin.com/in/himesh-rupchandani-1049bb377/)

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

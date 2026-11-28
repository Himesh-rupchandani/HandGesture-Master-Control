"""Local bridge between the browser dashboard and the host operating system."""
from __future__ import annotations

import platform
from pathlib import Path
from threading import RLock
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="HandGesture Master Control API", docs_url=None, redoc_url=None)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:3000", "http://localhost:3000"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

_lock = RLock()
_audio: Any = None
_brightness: Any = None
_init_error: str | None = None


def controllers():
    global _audio, _brightness, _init_error
    with _lock:
        if _audio is None or _brightness is None:
            try:
                from src.volume_control import SystemAudioController
                from src.brightness_control import SystemBrightnessController
                _audio = SystemAudioController()
                _brightness = SystemBrightnessController()
                _init_error = None
            except Exception as exc:
                _init_error = str(exc)
                raise
        return _audio, _brightness


def brightness_available() -> bool:
    try:
        from src.brightness_control import HAS_SBC, sbc
        if not HAS_SBC:
            return False
        displays = sbc.list_monitors()
        return bool(displays)
    except Exception:
        return False


class Level(BaseModel):
    value: int = Field(ge=0, le=100)


@app.get("/api/status")
def status():
    try:
        audio, bright = controllers()
        try:
            volume = int(audio.get_volume_pct())
        except Exception:
            volume = int(getattr(audio, "current_vol_pct", 50))
        try:
            current = bright.current_brightness
            if brightness_available():
                from src.brightness_control import sbc
                raw = sbc.get_brightness()
                if isinstance(raw, list) and raw:
                    current = raw[0]
                elif isinstance(raw, (int, float)):
                    current = raw
            brightness = int(current)
        except Exception:
            brightness = int(getattr(bright, "current_brightness", 50))
        available = brightness_available()
        return {
            "ok": True,
            "platform": platform.system(),
            "volume": max(0, min(100, volume)),
            "brightness": max(0, min(100, brightness)),
            "brightness_available": available,
            "volume_available": True,
            "message": None if available else "This display/driver does not expose software brightness control.",
        }
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"System controllers could not initialize: {exc}")


@app.post("/api/volume")
def set_volume(level: Level):
    try:
        audio, _ = controllers()
        audio.set_volume_pct(level.value)
        actual = int(audio.get_volume_pct())
        return {"ok": True, "value": max(0, min(100, actual))}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Could not change system volume: {exc}")


@app.post("/api/brightness")
def set_brightness(level: Level):
    if not brightness_available():
        raise HTTPException(status_code=501, detail="Brightness control is not supported by this display or operating-system driver.")
    try:
        _, bright = controllers()
        bright.set_brightness_pct(level.value)
        # The legacy controller suppresses driver exceptions; verify the OS value
        # so the browser never reports a successful hardware change on a no-op.
        from src.brightness_control import sbc
        import time
        time.sleep(0.12)
        raw = sbc.get_brightness()
        actual = int(raw[0] if isinstance(raw, list) else raw)
        if abs(actual - max(5, level.value)) > 5:
            raise RuntimeError(f"Display reported {actual}% after requesting {level.value}%.")
        return {"ok": True, "value": actual}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Could not change screen brightness: {exc}")


# Serve the built frontend from the same local origin for a one-command desktop experience.
dist = ROOT / "dist"
if dist.is_dir():
    app.mount("/", StaticFiles(directory=dist, html=True), name="frontend")

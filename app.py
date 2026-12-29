import json
import sys
from pathlib import Path
from typing import Any, Dict

from dashboard import GazeDashboard
from keystroke_controller import KeystrokeController
from vision_engine import VisionEngine

BASE_DIR = Path(__file__).resolve().parent


def load_json_file(path: Path, default: Dict[str, Any]) -> Dict[str, Any]:
    if not path.exists():
        return dict(default)
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else dict(default)
    except Exception as exc:
        print(f"[Warning] Failed to load {path.name}: {exc}. Using defaults.")
        return dict(default)


def main() -> int:
    default_config: Dict[str, Any] = {
        "camera_index": 0,
        "frame_width": 1280,
        "frame_height": 720,
        "cooldown_seconds": 0.55,
        "tilt_threshold": 6.5,
        "mouth_threshold": 0.14,
        "eyebrow_threshold": 0.05,
        "gaze_left_threshold": 0.42,
        "gaze_hold_seconds": 0.30,
        "draw_landmarks": True,
    }
    default_mappings: Dict[str, str] = {
        "eyebrow_raise": ";",
        "mouth_open": "{}",
        "head_tilt_left": "(",
        "head_tilt_right": ")",
        "double_blink": "_",
    }

    config = load_json_file(BASE_DIR / "config.json", default_config)
    mappings = load_json_file(BASE_DIR / "mappings.json", default_mappings)

    controller = KeystrokeController(enabled=True)
    vision = VisionEngine(config=config, mappings=mappings)
    dashboard = GazeDashboard(config=config, vision=vision, controller=controller)
    return dashboard.run()


if __name__ == "__main__":
    sys.exit(main())
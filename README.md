# GazeType
GazeType — a camera-assisted macOS coding and typing tool with safe eye-gaze directional erasing, customizable facial/head gesture shortcuts for coding symbols, and an auto-launching Sci-Fi HUD dashboard.


<div align="center">

<img src="data:image/svg+xml;utf8,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%271280%27%20height%3D%27380%27%20viewBox%3D%270%200%201280%20380%27%3E%3Cdefs%3E%3ClinearGradient%20id%3D%27bg%27%20x1%3D%270%27%20y1%3D%270%27%20x2%3D%271%27%20y2%3D%271%27%3E%3Cstop%20offset%3D%270%25%27%20stop-color%3D%27%23050814%27/%3E%3Cstop%20offset%3D%2755%25%27%20stop-color%3D%27%230b132b%27/%3E%3Cstop%20offset%3D%27100%25%27%20stop-color%3D%27%23190c33%27/%3E%3C/linearGradient%3E%3ClinearGradient%20id%3D%27bar%27%20x1%3D%270%27%20y1%3D%270%27%20x2%3D%271%27%20y2%3D%270%27%3E%3Cstop%20offset%3D%270%25%27%20stop-color%3D%27%2300f0ff%27/%3E%3Cstop%20offset%3D%2750%25%27%20stop-color%3D%27%239d4edd%27/%3E%3Cstop%20offset%3D%27100%25%27%20stop-color%3D%27%2300ff9d%27/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect%20width%3D%271280%27%20height%3D%27380%27%20rx%3D%2720%27%20fill%3D%27url%28%23bg%29%27/%3E%3Crect%20x%3D%272%27%20y%3D%272%27%20width%3D%271276%27%20height%3D%27376%27%20rx%3D%2718%27%20fill%3D%27none%27%20stroke%3D%27url%28%23bar%29%27%20stroke-opacity%3D%270.6%27%20stroke-width%3D%272%27/%3E%3Ccircle%20cx%3D%27210%27%20cy%3D%27190%27%20r%3D%27105%27%20fill%3D%27none%27%20stroke%3D%27%2300f0ff%27%20stroke-opacity%3D%270.35%27%20stroke-width%3D%272%27%20stroke-dasharray%3D%2710%208%27/%3E%3Ccircle%20cx%3D%27210%27%20cy%3D%27190%27%20r%3D%2774%27%20fill%3D%27none%27%20stroke%3D%27%239d4edd%27%20stroke-width%3D%272.5%27/%3E%3Cellipse%20cx%3D%27210%27%20cy%3D%27190%27%20rx%3D%27112%27%20ry%3D%2752%27%20fill%3D%27%23061124%27%20fill-opacity%3D%270.75%27%20stroke%3D%27%2300f0ff%27%20stroke-width%3D%273%27/%3E%3Ccircle%20cx%3D%27210%27%20cy%3D%27190%27%20r%3D%2728%27%20fill%3D%27%230b1e38%27%20stroke%3D%27%2300ff9d%27%20stroke-width%3D%272.5%27/%3E%3Ccircle%20cx%3D%27210%27%20cy%3D%27190%27%20r%3D%2712%27%20fill%3D%27%2300f0ff%27/%3E%3Ccircle%20cx%3D%27217%27%20cy%3D%27183%27%20r%3D%274%27%20fill%3D%27%23ffffff%27/%3E%3Ctext%20x%3D%27385%27%20y%3D%2792%27%20fill%3D%27%2300f0ff%27%20font-family%3D%27monospace%27%20font-size%3D%2714%27%20font-weight%3D%27700%27%20letter-spacing%3D%273%27%3EGAZETYPE%20//%20GAZE%20%26amp%3B%20SYMBOL%20COMPANION%3C/text%3E%3Ctext%20x%3D%27382%27%20y%3D%27168%27%20fill%3D%27%23ffffff%27%20font-family%3D%27sans-serif%27%20font-size%3D%2768%27%20font-weight%3D%27800%27%20letter-spacing%3D%273%27%3EGAZETYPE%3C/text%3E%3Ctext%20x%3D%27385%27%27%20y%3D%27212%27%20fill%3D%27%23b8d4f5%27%20font-family%3D%27sans-serif%27%20font-size%3D%2721%27%3ESafe%20Eye-Gaze%20Erase%20%E2%80%A2%20Custom%20Coding%20Symbols%20%E2%80%A2%20Sci-Fi%20HUD%3C/text%3E%3Crect%20x%3D%27385%27%20y%3D%27245%27%20width%3D%27220%27%20height%3D%2738%27%20rx%3D%2710%27%20fill%3D%27%230e1c36%27%20stroke%3D%27%2300f0ff%27%20stroke-opacity%3D%270.5%27/%3E%3Ctext%20x%3D%27403%27%20y%3D%27269%27%20fill%3D%27%2300f0ff%27%20font-family%3D%27monospace%27%20font-size%3D%2714%27%20font-weight%3D%27700%27%3EARMED%20GAZE%20ERASE%3C/text%3E%3Crect%20x%3D%27620%27%20y%3D%27245%27%20width%3D%27220%27%20height%3D%2738%27%20rx%3D%2710%27%20fill%3D%27%23180f30%27%20stroke%3D%27%239d4edd%27%20stroke-opacity%3D%270.6%27/%3E%3Ctext%20x%3D%27638%27%20y%3D%27269%27%20fill%3D%27%23e0c3fc%27%20font-family%3D%27monospace%27%20font-size%3D%2714%27%20font-weight%3D%27700%27%3E%3B%20%3A%20%7B%7D%20%28%29%20%5B%5D%20%22%22%3C/text%3E%3Crect%20x%3D%27855%27%20y%3D%27245%27%20width%3D%27245%27%20height%3D%2738%27%20rx%3D%2710%27%20fill%3D%27%2309241e%27%20stroke%3D%27%2300ff9d%27%20stroke-opacity%3D%270.5%27/%3E%3Ctext%20x%3D%27873%27%20y%3D%27269%27%20fill%3D%27%2300ff9d%27%20font-family%3D%27monospace%27%20font-size%3D%2714%27%20font-weight%3D%27700%27%3EZERO-TERMINAL%20HUD%3C/text%3E%3Cline%20x1%3D%27385%27%20y1%3D%27312%27%20x2%3D%271210%27%20y2%3D%27312%27%20stroke%3D%27%2300f0ff%27%20stroke-opacity%3D%270.2%27/%3E%3Ctext%20x%3D%27385%27%20y%3D%27340%27%20fill%3D%27%23849bb8%27%20font-family%3D%27monospace%27%20font-size%3D%2713%27%20letter-spacing%3D%271.5%27%3EMACOS%20//%20OPENCV%20%2B%20MEDIAPIPE%20//%20PYNPUT%3C/text%3E%3C/svg%3E" alt="GazeType Poster Banner" width="100%" />

### *Zero-Friction Coding. Guided by Gaze. Built for Flow.*

**A camera-assisted macOS typing & coding tool with safe eye-gaze directional erasing, customizable coding symbol shortcuts, and a Sci-Fi HUD.**

[![Platform](https://img.shields.io/badge/Platform-macOS-00f0ff?style=for-the-badge&logo=apple&logoColor=white)](https://www.apple.com/macos/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-9d4edd?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/Vision-OpenCV-00ff9d?style=for-the-badge)](https://pypi.org/project/opencv-python/)
[![MediaPipe](https://img.shields.io/badge/Landmarks-MediaPipe-00f0ff?style=for-the-badge)](https://pypi.org/project/mediapipe/)
[![pynput](https://img.shields.io/badge/Input-pynput-ff3366?style=for-the-badge)](https://pypi.org/project/pynput/)

[Overview](#-overview-what-goes-where-in-this-readme) • [Links](#-project-links--references) • [Architecture](#-system-architecture) • [Safety Lock](#-anti-accidental-delete-safety-state-machine) • [Symbols](#-default-gesture--symbol-matrix) • [Setup](#-installation--macos-setup)

</div>

---

## 📌 Overview (What Goes Where in This README)

This README puts the poster, project links, architecture, safety logic, symbol mappings, and setup guide together in one organized layout:

- **Top Poster & Badges:** Embedded vector HUD poster (`data:image/svg+xml`) at the very top, followed by tagline, badges, and quick section links.
- **Links & References:** All repository, platform, inspiration, and library links used in this project.
- **Why GazeType Exists & Features:** Explains the typo-fixing and symbol-hunting problem and how GazeType addresses it.
- **System Architecture & Safety Lock:** Shows how camera input, safety arming, `pynput` keystrokes, and the HUD connect without accidental text deletion.
- **Default Gesture Matrix, File Structure & Setup:** Lists default symbol bindings, project files, macOS setup steps, and progress checklist.

---

## 🔗 Project Links & References

- **GazeType Repository (Target Repo):** [https://github.com/ShadowSecMohit-X/gazetype](https://github.com/ShadowSecMohit-X/gazetype)
- **Builder GitHub Profile (`ShadowSecMohit-X`):** [https://github.com/ShadowSecMohit-X](https://github.com/ShadowSecMohit-X)
- **Previous Shipped Project (`DevSnap` Repo):** [https://github.com/ShadowSecMohit-X/devsnap-](https://github.com/ShadowSecMohit-X/devsnap-)
- **Previous Shipped Project (`DevSnap v1.0.0` Release):** [https://github.com/ShadowSecMohit-X/devsnap-/releases/tag/v1.0.0](https://github.com/ShadowSecMohit-X/devsnap-/releases/tag/v1.0.0)
- **Visual / README Inspiration (`kwe26/neneui`):** [https://github.com/kwe26/neneui](https://github.com/kwe26/neneui)
- **PHANTOM Hub & Projects:** [https://phantom.hackclub.com/](https://phantom.hackclub.com/)
- **Google Gemini Workspace:** [https://gemini.google.com/](https://gemini.google.com/)
- **OpenCV (PyPI):** [https://pypi.org/project/opencv-python/](https://pypi.org/project/opencv-python/)
- **MediaPipe (PyPI):** [https://pypi.org/project/mediapipe/](https://pypi.org/project/mediapipe/)
- **pynput (PyPI):** [https://pypi.org/project/pynput/](https://pypi.org/project/pynput/)
- **NumPy (PyPI):** [https://pypi.org/project/numpy/](https://pypi.org/project/numpy/)

---

## 🎯 Why GazeType Exists

When writing code or typing fast, two things slow down momentum:

1. **Typo Correction Friction:** Making a small mistake right behind your cursor and breaking typing rhythm to fix it.
2. **Symbol Hunting Friction:** Constantly reaching for `;`, `:`, `{}`, `()`, `[]`, and `""` while coding, which breaks posture and adds frustration over time.

**GazeType** uses camera tracking with a safety lock so normal eye movement never deletes text by accident, while making coding symbols fast and customizable.

---

## ⚡ Core Features

- **🛡️ Anti-Accidental-Delete Eye-Gaze Erasing:** Looking around the screen or reading naturally does **not** delete text. A deliberate hold (`1.1s`) arms delete mode—looking left erases left (`Backspace`), and looking right erases right (`Delete`).
- **🔣 Smart Coding Symbol & Pair Insertion:** Supports normal characters (`;`, `:`) and `pair_inside` mode (`()`, `{}`, `[]`, `""`), which inserts both characters and steps the cursor inside so you keep typing smoothly.
- **🎛️ Customizable Mappings & Thresholds:** Symbol bindings live in `mappings.json` and safety/camera settings live in `config.json` so users can customize them.
- **🖥️ Zero-Terminal Sci-Fi HUD (`dashboard.py` + `app.py`):** Launches a local dashboard automatically on an open port in your browser for controls and customization.

---

## 🧠 System Architecture

```text
+-------------------------------------------------------------------------+
|                       WEBCAM STREAM (OpenCV)                            |
|               Live Frame Capture + Face / Iris Landmarks                |
+------------------------------------+------------------------------------+
                                     |
                                     v
+-------------------------------------------------------------------------+
|                   VISION & SAFETY ENGINE (vision_engine.py)             |
|  • Iris Gaze Ratio (Left / Center / Right)                              |
|  • Eye Aspect Ratio (EAR) -> Blink / Double Blink / Arm Hold            |
|  • Brow Raise / Head Nod / Mouth Open / Wink Detection                  |
|  • Safety Lock & Cooldown Guard (Ignores Natural Glances)               |
+-------------------+------------------------------------+----------------+
                    |                                    |
        (Armed Gaze Direction)               (Confirmed Gesture Trigger)
                    |                                    |
                    v                                    v
+-------------------------------------------------------------------------+
|                 KEYSTROKE CONTROLLER (keystroke_controller.py)          |
|  • erase_left() / erase_right()            • type_text()                |
|  • pynput Active Window Injection          • type_pair_inside()         |
+------------------------------------+------------------------------------+
                                     ^
                                     | (Config & Mapping Sync)
+------------------------------------+------------------------------------+
|              APP LAUNCHER & SCI-FI HUD (app.py + dashboard.py)          |
|  • Auto-Port Server & Browser Launch   • Live Controls & Customizer       |
+-------------------------------------------------------------------------+
```

---

## 🛡️ Anti-Accidental-Delete Safety State Machine

```text
[ IDLE / NATURAL EYE MOVEMENT ]
   │  (Normal glancing or reading -> No deletion occurs)
   │
   ▼  Intentional Arm Hold (delete_arm_hold_seconds: 1.1s)
[ DELETE ARMED ]
   │  • Gaze Left  (< gaze_left_threshold)  held for gaze_erase_hold_seconds -> Erase Left
   │  • Gaze Right (> gaze_right_threshold) held for gaze_erase_hold_seconds -> Erase Right
   │
   ▼  Neutral Gaze / Release
[ DISARMED -> BACK TO IDLE ]
```

---

## ⌨️ Default Gesture & Symbol Matrix

| Gesture Key | Default Trigger | Default Output | Mode | Behavior |
| :--- | :--- | :---: | :--- | :--- |
| `double_blink` | Quick Double Blink | `;` | `text` | Types semicolon `;` |
| `left_wink` | Left Wink | `:` | `text` | Types colon `:` |
| `right_wink` | Right Wink | `()` | `pair_inside` | Types `()` and moves cursor inside |
| `brow_raise` | Eyebrow Raise | `{}` | `pair_inside` | Types `{}` and moves cursor inside |
| `head_nod` | Quick Head Nod | `[]` | `pair_inside` | Types `[]` and moves cursor inside |
| `mouth_open` | Mouth Open | `""` | `pair_inside` | Types `""` and moves cursor inside |

---

## 🗂️ Project Structure

```text
GazeType/
├── app.py                   # Unified entry point (starts engine + opens HUD)
├── vision_engine.py         # Webcam, iris gaze, facial/head gestures & safety lock
├── keystroke_controller.py  # Keystroke typing, pair_inside cursor step & erase helpers
├── dashboard.py             # Sci-Fi HUD web dashboard & control API
├── config.json              # Camera, safety timers & detection thresholds
├── mappings.json            # Customizable gesture-to-symbol mappings
├── requirements.txt         # Python package dependencies
└── README.md                # Full project documentation & embedded poster
```

---

## 🚀 Installation & macOS Setup

### 1. Install Dependencies
```bash
pip3 install -r requirements.txt
```

### 2. macOS Permissions
On **macOS**, go to **System Settings → Privacy & Security** and enable permissions for your terminal/Python runner under:
- **Camera** (for webcam frame capture)
- **Accessibility** (for `pynput` typing and keystroke injection)

### 3. Run the Project
```bash
python3 app.py
```

---

## 🗺️ Roadmap & Current Progress

- [x] Project folder structure, `requirements.txt`, `config.json`, and `mappings.json`
- [x] `keystroke_controller.py` (`type_text`, `type_pair_inside`, `execute_mapping`, `erase_left`, `erase_right`)
- [x] Embedded poster & full `README.md` with project and reference links
- [ ] `vision_engine.py` (camera + iris/gesture tracking + safety state machine)
- [ ] `dashboard.py` & `app.py` (auto-launching Sci-Fi HUD & customizer)

---

<div align="center">

Built step-by-step on macOS with Python, OpenCV, MediaPipe, and `pynput`.

</div>

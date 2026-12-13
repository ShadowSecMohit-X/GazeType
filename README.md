# GazeType

**GazeType** is a macOS camera-assisted typing and coding companion that uses eye-gaze tracking with a safety lock to erase text 
without accidental deletes, lets you type or customize coding symbols (`;`, `:`, `{}`, `()`, `[]`, `""`), and provides a Sci-Fi HUD 
dashboard.


# GazeType

A hands-free typing tool I built using Python, webcam gaze/blink tracking, and a web dashboard. I'm still learning computer vision and web stuff, so some parts are simple and rough around the edges, but it works for testing and trying things out!

## Demo Link
Live demo (if hosted): `http://127.0.0.1:5500`

## What it does
- Tracks gaze/eye movement and blinks using the camera
- Shows a live vision dashboard (`index.html`) and connects with the Python app (`app.py`, `dashboard.py`, `vision_engine.py`, `keystroke_controller.py`)
- Uses `config.json` and `mappings.json` for settings and key mappings

## How to run it
1. Clone or download this repo and open the folder:

 pip3 install -r requirements.txt
 python3 bridge.py
   

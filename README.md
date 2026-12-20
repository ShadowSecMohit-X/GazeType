# gazetype

tried making a macos thing where camera/gaze + pynput lets me do backspace/keys without touching the keyboard as much while coding. honestly it still feels experimental and a bit janky.

## files in here
- app.py (main loop)
- vision_engine.py (camera/gaze stuff)
- keystroke_controller.py (pynput key triggers)
- dashboard.py / bridge.py / index.html (local UI/bridge experiments)

## how i run it
pip3 install -r requirements.txt
python3 app.py

on macos you have to allow accessibility + camera permissions or pynput/camera just complains.

## bugs / stuff that breaks
- false triggers happen if lighting changes or i move my head fast
- dashboard/bridge part is rough and sometimes needs a restart
- only tested on my own setup

## ai note
used AI for help debugging, blueprint of project 

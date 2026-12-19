# Real-Time Driver Drowsiness Detection System

A beginner-friendly Python computer-vision project that monitors eye closure
through a webcam. It uses MediaPipe Face Mesh landmarks and the Eye Aspect
Ratio (EAR). If the eyes remain below the configured EAR threshold for a
sustained period, an audio alarm is played.

The repository also includes a static project information page
(`public/index.html`)
that can be hosted on Vercel. It does not run the detector or access a webcam;
the Python application must run locally on a computer with a webcam.

> **Safety notice:** This is an educational prototype, not a certified driver
monitoring or safety system. It can miss drowsiness or produce false alarms.
Never rely on it to decide whether it is safe to drive. If tired, stop in a
safe place and rest. Do not test while driving.

## Features
- Live webcam feed using OpenCV
- Face and eye landmark detection using MediaPipe
- Eye Aspect Ratio calculation
- Configurable closed-eye duration threshold
- Repeating audio warning using pygame
- Live status, EAR value, and closed-eye timer

## Requirements
- Python 3.10 or 3.11 recommended
- Working webcam and speakers
- Windows, macOS, or Linux

## Setup (Windows / VS Code)

1. Extract the ZIP and open the `Driver-Drowsiness-Detection` folder in VS Code.
2. Open the terminal (`Ctrl + ``).
3. Create a virtual environment:

   ```powershell
   py -3.11 -m venv .venv
   .venv\\Scripts\\Activate.ps1
   ```

   If `py -3.11` is unavailable, install Python 3.11 first, then use
   `python -m venv .venv`.

4. Update pip and install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Start the application:

   ```powershell
   python main.py
   ```

6. Allow webcam access if Windows asks. Look toward the camera in a well-lit
   room. Press `Q` or `Esc` to close the application.

## Configuration

Edit the constants at the top of `main.py`:
- `CAMERA_INDEX = 0`: try `1` if the default webcam is not selected.
- `EAR_THRESHOLD = 0.21`: eye-closure EAR threshold; values vary by person,
  camera angle, and lighting.
- `CLOSED_EYE_SECONDS = 1.5`: duration before the warning is triggered.

These are starting values, not medically validated thresholds. Calibrate only
in a safe, stationary setting.

## Troubleshooting

- **Camera will not open:** close other apps using the webcam; check Windows
  Settings > Privacy & security > Camera; try camera index `1`.
- **MediaPipe installation fails:** use 64-bit Python 3.10 or 3.11, recreate
  the virtual environment, and reinstall requirements.
- **No sound:** check speaker volume and Windows output device. Confirm
  `alarm.wav` is present in this folder.
- **False alerts:** improve lighting, face the camera, and adjust the EAR
  threshold cautiously.

## Project structure

```text
Driver-Drowsiness-Detection/
├── main.py
├── drowsiness_detector.py
├── alarm.py
├── alarm.wav
├── requirements.txt
├── public/
│   └── index.html
├── vercel.json
├── README.md
└── .gitignore
```

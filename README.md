### Countdown Timer (PyQt5)

A simple countdown timer application built with PyQt5. The UI is loaded from `countdowntimer.ui` and styled using `style_alarm.qss`.

### Prerequisites
- Python 3.8 or newer
- pip

### Setup and Run (Windows PowerShell)
1) Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2) Install dependencies:

```powershell
pip install -r requirements.txt
```

3) Run the app:

```powershell
python countdowntimer.py
```

Note: Run from the project root so `countdowntimer.ui` and `style_alarm.qss` are resolved correctly.

### Project Structure
- `countdowntimer.py`: Application logic and UI bootstrapping
- `countdowntimer.ui`: Qt Designer file
- `style_alarm.qss`: UI stylesheet
- `alarm.wav` and `764538__xxkronosxx__clockring.wav`: Audio assets (large files)

### Git and Large Files (Git LFS)
This repository tracks `.wav` files with Git LFS. After cloning, ensure LFS is enabled:

```powershell
git lfs install
```

If audio files were previously committed without LFS, the setting only applies to future commits. Migrating history to LFS is optional and not required for normal use.

### Development
- Edit `countdowntimer.ui` in Qt Designer to adjust the UI.
- Modify styles in `style_alarm.qss` as needed.


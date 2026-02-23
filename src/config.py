from pathlib import Path

# Base directory (project root)
BASE_DIR = Path(__file__).resolve().parent.parent


# Data Paths


DATA_DIR = BASE_DIR / "data"
INPUT_DIR = DATA_DIR / "input"
TEMP_DIR = DATA_DIR / "temp"
OUTPUT_DIR = DATA_DIR / "output"

# Input Video
INPUT_VIDEO = INPUT_DIR / "k_demo.mp4"

# Extracted Files
CLIP_VIDEO = TEMP_DIR / "clip.mp4"
CLIP_AUDIO = TEMP_DIR / "clip.wav"

# Final Output
FINAL_VIDEO = OUTPUT_DIR / "final_dubbed.mp4"

# ----------------------
# Extraction Settings
# ----------------------

START_TIME = "00:00:05"
DURATION = 15



DRIVE_URL = None

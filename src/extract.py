import subprocess
from pathlib import Path
from src import config


def extract_clip():
    config.TEMP_DIR.mkdir(parents=True, exist_ok=True)

    input_path = config.INPUT_VIDEO

    if config.DRIVE_URL:
        import gdown
        print("Downloading from Google Drive...")
        gdown.download(config.DRIVE_URL, str(input_path), quiet=False)

    if not input_path.exists():
        raise FileNotFoundError(f"{input_path} not found.")

    print("Extracting clip...")

    subprocess.run([
        "ffmpeg",
        "-ss", config.START_TIME,
        "-i", str(input_path),
        "-t", str(config.DURATION),
        "-c:v", "libx264",
        "-preset", "fast",
        "-c:a", "aac",
        "-ar", "16000",
        "-ac", "1",
        str(config.CLIP_VIDEO)
    ], check=True)

    print("Extracting audio...")

    subprocess.run([
        "ffmpeg",
        "-i", str(config.CLIP_VIDEO),
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", "16000",
        "-ac", "1",
        str(config.CLIP_AUDIO)
    ], check=True)

    return config.CLIP_VIDEO, config.CLIP_AUDIO
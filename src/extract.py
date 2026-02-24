import os
import subprocess
import sys
from pathlib import Path
import time



class AudioExtractor:
    """Extract and process audio from video"""

    def __init__(self, output_dir='content/temp'):
        self.output_dir = output_dir
        Path(output_dir).mkdir(parents=True, exist_ok=True)

    def extract_clip(self, input_video, start_time=5, duration=15):
        """Extract video clip"""
        print(f"  📹 Extracting {duration}s clip starting at {start_time}s...")
        clip_path = f"{self.output_dir}/clip.mp4"
        cmd = f"ffmpeg -ss {start_time} -i {input_video} -t {duration} -c:v libx264 -preset fast -c:a aac -ar 16000 -ac 1 {clip_path} -y -loglevel error"
        subprocess.run(cmd, shell=True, check=True)
        return clip_path

    def extract_audio(self, video_path):
        """Extract audio from video"""
        print("  🔊 Extracting audio...")
        audio_path = f"{self.output_dir}/original_audio.wav"
        cmd = f"ffmpeg -i {video_path} -vn -acodec pcm_s16le -ar 16000 -ac 1 {audio_path} -y -loglevel error"
        subprocess.run(cmd, shell=True, check=True)
        return audio_path
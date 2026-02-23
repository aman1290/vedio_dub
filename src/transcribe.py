from huggingface_hub import login
login("HF_token")

import torch
import torchaudio
from transformers import AutoModel, AutoProcessor

MODEL_NAME = "ai4bharat/indic-conformer-600m-multilingual"

# Load once (important for performance)
model = AutoModel.from_pretrained(
    MODEL_NAME,
    trust_remote_code=True
)

processor = AutoProcessor.from_pretrained(
    MODEL_NAME,
    trust_remote_code=True
)

def transcribe_audio(audio_path: str, language: str = "kn") -> str:
    """
    Returns transcription of given audio file.
    """

    # Load audio
    wav, sr = torchaudio.load(audio_path)

    # Convert to mono
    wav = torch.mean(wav, dim=0, keepdim=True)

    # Resample to 16kHz if needed
    target_sr = 16000
    if sr != target_sr:
        resampler = torchaudio.transforms.Resample(sr, target_sr)
        wav = resampler(wav)

    # Run model
    with torch.no_grad():
        transcription = model(wav, language, "ctc")

    return transcription
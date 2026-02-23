from src.transcribe import transcribe_audio

def main():
    result = transcribe_audio("clip.wav", language="kn")
    print("Transcription:", result)

if __name__ == "__main__":
    main()
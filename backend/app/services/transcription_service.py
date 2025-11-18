import whisper
from typing import Dict

def transcribe_audio(audio_path: str) -> Dict:
    """
    Transcribe audio using Whisper.
    """
    # Load Whisper model
    model = whisper.load_model("base")
    
    # Transcribe audio
    result = model.transcribe(audio_path)
    
    return {
        "text": result["text"],
        "language": result["language"],
        "segments": result["segments"]
    }
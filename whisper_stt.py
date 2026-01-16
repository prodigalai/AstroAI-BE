import os
import whisper

model_name = os.environ.get("WHISPER_MODEL", "tiny")
model = whisper.load_model(model_name)  # tiny / base / small

def transcribe_audio(path: str):
    result = model.transcribe(
        path,
        language=None,   # auto Hindi/English
        fp16=False       # CPU safe
    )
    return {
        "text": result.get("text", "").strip(),
        "language": result.get("language", "unknown")
    }

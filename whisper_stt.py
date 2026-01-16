import whisper

model = whisper.load_model("base")  # tiny / base / small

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

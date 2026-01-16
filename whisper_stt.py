import os
import whisper

# Lazy loading: model will only load when first request comes
_model = None

def get_model():
    global _model
    if _model is None:
        model_name = os.environ.get("WHISPER_MODEL", "tiny")
        print(f"Loading Whisper model: {model_name}")
        _model = whisper.load_model(model_name)
    return _model

def transcribe_audio(path: str):
    model = get_model()
    result = model.transcribe(
        path,
        language=None,   # auto Hindi/English
        fp16=False       # CPU safe
    )
    return {
        "text": result.get("text", "").strip(),
        "language": result.get("language", "unknown")
    }

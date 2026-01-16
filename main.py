from fastapi import FastAPI, UploadFile, File
import tempfile, os
from whisper_stt import transcribe_audio

app = FastAPI()

@app.post("/api/voice/transcribe")
async def transcribe(file: UploadFile = File(...)):
    if not file.filename.endswith((".wav", ".mp3", ".m4a")):
        return {"success": False, "error": "Unsupported file"}

    with tempfile.NamedTemporaryFile(delete=False, suffix=".m4a") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    try:
        result = transcribe_audio(tmp_path)
        return {
            "success": True,
            "transcript": result["text"],
            "language": result["language"]
        }
    finally:
        os.remove(tmp_path)

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

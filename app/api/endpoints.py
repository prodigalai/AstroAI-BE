from fastapi import APIRouter, UploadFile, File, Form, HTTPException, BackgroundTasks, Depends
from typing import Optional
import os
from app.config.settings import get_settings

from app.services.stt_provider import STTProvider
from app.services.google_stt import GoogleSTTService
from app.utils.file_utils import save_upload_file, delete_file

router = APIRouter()

from app.services.openai_stt import OpenAIWhisperService
from app.services.elevenlabs_stt import ElevenLabsSTTService

# Dependency to get STT Service
# This allows easy swapping of providers (e.g., using env var to switch to Whisper)
def get_stt_provider() -> STTProvider:
    settings = get_settings()
    if settings.STT_PROVIDER == "openai":
        return OpenAIWhisperService()
    if settings.STT_PROVIDER == "elevenlabs":
        return ElevenLabsSTTService()
    return GoogleSTTService()

ALLOWED_EXTENSIONS = {".m4a", ".wav", ".mp3"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

@router.post("/voice/upload")
async def upload_voice(
    file: UploadFile = File(...),
    language: Optional[str] = Form(None),
    background_tasks: BackgroundTasks = BackgroundTasks(),
    stt_service: STTProvider = Depends(get_stt_provider)
):
    # 1. Validation
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"Unsupported file type. Allowed: {ALLOWED_EXTENSIONS}")
    
    # Check size (approximate, as content-length can be missing or spoofed, but good for first check)
    # Ideally, we check while reading, but for simplicity/speed here:
    if file.size and file.size > MAX_FILE_SIZE:
         raise HTTPException(status_code=413, detail="File too large. Limit is 10MB.")

    temp_file_path = ""
    try:
        # 2. Save File
        temp_file_path = await save_upload_file(file)
        
        # 3. Transcribe
        transcript, confidence, detected_lang = await stt_service.transcribe(temp_file_path, language)
        
        # 4. Generate Audio Response (ElevenLabs)
        # We auto-generate speech for the transcript to demonstrate the "Voice Loop"
        audio_base64 = None
        try:
            # Instantiate service (in prod, use dependency injection)
            tts_service = ElevenLabsService()
            if transcript:
                audio_bytes = await tts_service.text_to_speech(transcript)
                import base64
                audio_base64 = base64.b64encode(audio_bytes).decode('utf-8')
        except Exception as tts_error:
            print(f"TTS Generation failed: {tts_error}")
        
        # 5. Response
        return {
            "success": True,
            "transcript": transcript,
            "language": detected_lang,
            "confidence": confidence,
            "audio_base64": audio_base64  # Frontend can play this immediately
        }

    except Exception as e:
        # Log the error in a real app
        print(f"Error processing voice upload: {e}")
        status_code = 500
        if "File size exceeds" in str(e):
            status_code = 413
            
        return {
            "success": False,
            "error": str(e)
        }
        
    finally:
        # 5. Cleanup
        # We use background tasks to ensure it cleans up, or just do it here since we are returning.
        # Doing it in finally block ensures it happens before response is fully finalized/sent or immediately after.
        if temp_file_path:
             # Just direct cleanup call to be safe as we await it or sync
             delete_file(temp_file_path)

from pydantic import BaseModel
from fastapi.responses import Response
from app.services.elevenlabs_service import ElevenLabsService

class TTSRequest(BaseModel):
    text: str
    voice_id: Optional[str] = None

@router.post("/voice/tts")
async def text_to_speech(
    request: TTSRequest,
    # In a real app, inject via dependency
    tts_service: ElevenLabsService = Depends(lambda: ElevenLabsService())
):
    try:
        audio_content = await tts_service.text_to_speech(request.text, request.voice_id)
        return Response(content=audio_content, media_type="audio/mpeg")
    except Exception as e:
         print(f"Error processing TTS: {e}")
         raise HTTPException(status_code=500, detail=str(e))


import os
from typing import Tuple, Optional
from openai import AsyncOpenAI
from app.services.stt_provider import STTProvider
from app.config.settings import get_settings

settings = get_settings()

class OpenAIWhisperService(STTProvider):
    def __init__(self):
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not set.")
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

    async def transcribe(self, audio_path: str, language_code: Optional[str] = None) -> Tuple[str, float, str]:
        """
        Transcribes audio using OpenAI Whisper model.
        Note: Whisper API doesn't return confidence scores by default in the simple transcription endpoint.
        """
        try:
            with open(audio_path, "rb") as audio_file:
                # Whisper handles most formats (mp3, wav, m4a) natively
                response = await self.client.audio.transcriptions.create(
                    model="whisper-1", 
                    file=audio_file,
                    language=language_code if language_code else None
                )
            
            transcript = response.text
            # Fake confidence 1.0 since API doesn't provide it easily without verbose_json
            # Use verbose_json if segment-level confidence is needed, but for simple text it's not standard
            confidence = 1.0 
            
            return transcript, confidence, language_code or "detected"

        except Exception as e:
            print(f"Error calling OpenAI Whisper: {e}")
            raise e

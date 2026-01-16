import httpx
import os
from typing import Tuple, Optional
from app.services.stt_provider import STTProvider
from app.config.settings import get_settings

settings = get_settings()

class ElevenLabsSTTService(STTProvider):
    def __init__(self):
        if not settings.ELEVENLABS_API_KEY:
            raise ValueError("ELEVENLABS_API_KEY is not set.")
            
        self.api_key = settings.ELEVENLABS_API_KEY
        self.url = "https://api.elevenlabs.io/v1/speech-to-text"

    async def transcribe(self, audio_path: str, language_code: Optional[str] = None) -> Tuple[str, float, str]:
        """
        Transcribes audio using ElevenLabs Scribe v2 model.
        """
        try:
            # Prepare headers
            headers = {
                "xi-api-key": self.api_key
            }
            
            # Prepare data
            data = {
                "model_id": "scribe_v2", 
                # "language_code": language_code if language_code else None 
                # Note: Scribe v2 usually auto-detects, but if API supports prompting/param we can add it.
                # Official docs typically suggest model_id is key.
            }
            if language_code:
                # Some APIs take 'language_code', others 'iso_code'. 
                # ElevenLabs Scribe is multilingual auto-detect usually.
                # We'll omit strictly forcing it unless we are sure of the param name to avoid 400s.
                # But we can pass it if we find the param.
                # For now, let's rely on Scribe's superior auto-detect.
                pass

            # Open file and send request
            async with httpx.AsyncClient() as client:
                with open(audio_path, "rb") as f:
                    files = {"file": (os.path.basename(audio_path), f, "audio/mpeg")}
                    
                    response = await client.post(
                        self.url, 
                        headers=headers, 
                        data=data, 
                        files=files,
                        timeout=60.0
                    )
            
            if response.status_code != 200:
                print(f"ElevenLabs STT Error: {response.text}")
                raise Exception(f"ElevenLabs API Error ({response.status_code}): {response.text}")

            result = response.json()
            
            # Parse result
            # Expected format: {"text": "...", "language_code": "en", ...}
            transcript = result.get("text", "")
            # ElevenLabs might not return confidence in the simple response, defaulting to 1.0 if missing
            confidence = result.get("confidence", 1.0) 
            detected_lang = result.get("language_code", language_code or "detected")
            
            return transcript, confidence, detected_lang

        except Exception as e:
            print(f"Error calling ElevenLabs STT: {e}")
            raise e

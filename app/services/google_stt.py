import os
from typing import Tuple, Optional
from google.cloud import speech
from app.services.stt_provider import STTProvider
from app.config.settings import get_settings

settings = get_settings()

class GoogleSTTService(STTProvider):
    def __init__(self):
        # We instantiate the client lazily to avoid event loop issues in threads
        # Note: In production, ensure GOOGLE_APPLICATION_CREDENTIALS is set 
        # or credentials are explicitly passed.
        self.client = None
        
    async def _get_client(self):
        if self.client:
            return self.client
        try:
            self.client = speech.SpeechAsyncClient()
            return self.client
        except Exception as e:
            print(f"WARNING: Google STT Client could not be initialized: {e}")
            return None
        
    def _map_language(self, lang_hint: Optional[str]) -> str:
        """Map simple language codes to BCP-47 codes."""
        if not lang_hint:
             return settings.DEFAULT_LANGUAGE_CODE
             
        lang_map = {
            "en": "en-US",
            "english": "en-US",
            "hi": "hi-IN",
            "hindi": "hi-IN"
        }
        return lang_map.get(lang_hint.lower(), settings.DEFAULT_LANGUAGE_CODE)

    async def transcribe(self, audio_path: str, language_code: Optional[str] = None) -> Tuple[str, float, str]:
        target_lang = self._map_language(language_code)
        
        client = await self._get_client()
        if not client:
            # Fallback for when credentials are not set up
            return "Mock Transcript: Google Credentials invalid or missing. Please check your .env file.", 0.0, target_lang
        
        # Read the file content
        with open(audio_path, "rb") as audio_file:
            content = audio_file.read()

        audio = speech.RecognitionAudio(content=content)
        
        # Let's try to detect extension from path
        ext = os.path.splitext(audio_path)[1].lower()
        encoding = speech.RecognitionConfig.AudioEncoding.ENCODING_UNSPECIFIED
        
        if ext == ".wav":
             encoding = speech.RecognitionConfig.AudioEncoding.LINEAR16
        elif ext == ".mp3":
             encoding = speech.RecognitionConfig.AudioEncoding.MP3
        
        config = speech.RecognitionConfig(
            encoding=encoding,
            language_code=target_lang,
            enable_automatic_punctuation=True,
        )

        try:
            response = await client.recognize(config=config, audio=audio)

            if not response.results:
                return "", 0.0, target_lang

            # Get the best alternative
            best_result = response.results[0].alternatives[0]
            transcript = best_result.transcript
            confidence = best_result.confidence

            return transcript, confidence, target_lang
        except Exception as e:
            # Log error and re-raise or return empty
            print(f"Error calling Google STT API: {e}")
            raise e

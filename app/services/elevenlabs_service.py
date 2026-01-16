import httpx
from app.config.settings import get_settings

settings = get_settings()

class ElevenLabsService:
    def __init__(self):
        self.base_url = "https://api.elevenlabs.io/v1"
        self.headers = {
            "xi-api-key": settings.ELEVENLABS_API_KEY,
            "Content-Type": "application/json"
        }

    async def text_to_speech(self, text: str, voice_id: str = None) -> bytes:
        """
        Converts text to speech using ElevenLabs API.
        Returns audio bytes (mp3).
        """
        if not voice_id:
            voice_id = settings.ELEVENLABS_VOICE_ID

        url = f"{self.base_url}/text-to-speech/{voice_id}"
        
        payload = {
            "text": text,
            "model_id": "eleven_monolingual_v1",
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.5
            }
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(url, json=payload, headers=self.headers, timeout=30.0)
            
            if response.status_code != 200:
                raise Exception(f"ElevenLabs API Error: {response.text}")
                
            return response.content

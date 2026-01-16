import os
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    APP_NAME: str = "AstorAI Voice Backend"
    DEBUG: bool = False
    GOOGLE_APPLICATION_CREDENTIALS: str = ""
    UPLOAD_DIR: str = "/tmp/voice_uploads"
    
    # STT Settings
    STT_PROVIDER: str = "google" # Options: "google", "openai", "elevenlabs"
    DEFAULT_LANGUAGE_CODE: str = "en-US"
    OPENAI_API_KEY: str = ""
    
    # TTS Settings
    ELEVENLABS_API_KEY: str = ""
    ELEVENLABS_VOICE_ID: str = "21m00Tcm4TlvDq8ikWAM" # Default voice (Rachel)
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()

# Ensure upload directory exists
os.makedirs(get_settings().UPLOAD_DIR, exist_ok=True)

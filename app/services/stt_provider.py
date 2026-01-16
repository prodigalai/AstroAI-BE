from abc import ABC, abstractmethod
from typing import Optional, Tuple

class STTProvider(ABC):
    """
    Abstract Base Class for Speech-to-Text providers.
    """
    
    @abstractmethod
    async def transcribe(self, audio_path: str, language_code: Optional[str] = None) -> Tuple[str, float, str]:
        """
        Transcribe audio file to text.
        
        Args:
            audio_path: Path to the audio file on disk.
            language_code: Optional language code hint (e.g., 'en-US', 'hi-IN').
            
        Returns:
            Tuple containing:
            - transcript (str): The transcribed text.
            - confidence (float): Confidence score (0.0 to 1.0).
            - language (str): Detected or used language code.
        """
        pass

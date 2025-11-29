"""
Audio generation service for text-to-speech
"""
from typing import Optional, Tuple
import io


class AudioGeneratorService:
    """Service for generating audio from text"""
    
    def __init__(self):
        """Initialize audio generator"""
        try:
            import pyttsx3
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 150)  # Speed of speech
            self.engine.setProperty('volume', 0.9)  # Volume
        except ImportError:
            self.engine = None
            print("pyttsx3 not installed. Audio generation disabled.")
    
    def generate_audio(self, text: str, language: str = "en") -> Optional[bytes]:
        """
        Generate audio from text
        
        Args:
            text: Text to convert to speech
            language: Language code (default: en)
        
        Returns:
            Audio bytes or None if generation fails
        """
        if not self.engine:
            return None
        
        try:
            # Create a temporary file to save audio
            import tempfile
            import os
            
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
                tmp_path = tmp_file.name
            
            # Generate speech
            self.engine.save_to_file(text, tmp_path)
            self.engine.runAndWait()
            
            # Read audio file
            with open(tmp_path, 'rb') as f:
                audio_data = f.read()
            
            # Clean up
            os.unlink(tmp_path)
            
            return audio_data
        
        except Exception as e:
            print(f"Error generating audio: {str(e)}")
            return None
    
    def generate_first_aid_audio(self, first_aid_steps: list) -> Optional[bytes]:
        """
        Generate audio for first aid steps
        
        Args:
            first_aid_steps: List of first aid steps
        
        Returns:
            Audio bytes
        """
        if not self.engine:
            return None
        
        # Combine steps into readable text
        text = "First Aid Instructions. "
        for i, step in enumerate(first_aid_steps, 1):
            if isinstance(step, dict):
                title = step.get('title', '')
                description = step.get('description', '')
                text += f"Step {i}: {title}. {description}. "
            else:
                text += f"Step {i}: {step}. "
        
        return self.generate_audio(text)
    
    def split_text_for_speech(self, text: str, max_chars: int = 500) -> list:
        """
        Split text into chunks for better speech synthesis
        
        Args:
            text: Text to split
            max_chars: Maximum characters per chunk
        
        Returns:
            List of text chunks
        """
        sentences = text.split('. ')
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            if len(current_chunk) + len(sentence) + 2 <= max_chars:
                current_chunk += sentence + ". "
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + ". "
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks
    
    def set_speech_rate(self, rate: int) -> None:
        """
        Set speech rate (slower to faster)
        
        Args:
            rate: Speech rate (50-300, default 150)
        """
        if self.engine:
            self.engine.setProperty('rate', max(50, min(300, rate)))
    
    def set_speech_volume(self, volume: float) -> None:
        """
        Set speech volume
        
        Args:
            volume: Volume level (0.0-1.0)
        """
        if self.engine:
            self.engine.setProperty('volume', max(0.0, min(1.0, volume)))

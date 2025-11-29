"""
Voice Input Service - Speech-to-text for user input
"""
import speech_recognition as sr
from typing import Optional, Dict, Any
import threading


class VoiceInputService:
    """Service for capturing and converting voice input to text"""
    
    def __init__(self):
        """Initialize voice input service"""
        try:
            self.recognizer = sr.Recognizer()
            self.recognizer.energy_threshold = 4000
            self.recognizer.dynamic_energy_threshold = True
            self.available = True
        except Exception as e:
            print(f"Voice input not available: {str(e)}")
            self.available = False
    
    def capture_voice_input(self, timeout: int = 10) -> Optional[str]:
        """
        Capture voice input from microphone
        
        Args:
            timeout: Maximum time to listen in seconds
        
        Returns:
            Recognized text or None if failed
        """
        if not self.available:
            return None
        
        try:
            with sr.Microphone() as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
                # Listen for voice
                audio = self.recognizer.listen(source, timeout=timeout)
                
                # Recognize speech using Google Speech Recognition
                text = self.recognizer.recognize_google(audio)
                return text
        
        except sr.RequestError as e:
            print(f"Could not request results: {str(e)}")
            return None
        except sr.UnknownValueError:
            return None
        except Exception as e:
            print(f"Error capturing voice: {str(e)}")
            return None
    
    def transcribe_injury_description(self) -> Optional[Dict[str, Any]]:
        """
        Transcribe user describing their injury
        
        Returns:
            Dictionary with transcribed text and metadata
        """
        text = self.capture_voice_input(timeout=15)
        
        if text:
            return {
                "status": "success",
                "transcription": text,
                "injury_description": text
            }
        else:
            return {
                "status": "failed",
                "error": "Could not understand audio"
            }
    
    def extract_injury_type_from_voice(self, voice_text: str) -> Optional[str]:
        """
        Extract injury type from voice input
        
        Args:
            voice_text: Transcribed voice text
        
        Returns:
            Detected injury type
        """
        voice_text = voice_text.lower()
        
        # Injury type keywords
        injury_keywords = {
            "cut": ["cut", "wound", "bleeding", "laceration"],
            "burn": ["burn", "burnt", "scorched", "heat"],
            "fracture": ["fracture", "broken", "break", "crack"],
            "head injury": ["head", "concussion", "impact", "knocked"],
            "shock": ["shock", "shocked", "pale"],
            "allergic reaction": ["allergy", "allergic", "reaction", "rash"],
            "severe bleeding": ["severe bleed", "heavy bleed", "gushing"],
            "choking": ["choking", "choke", "can't breath"],
            "poisoning": ["poison", "toxic", "ingested"],
        }
        
        for injury, keywords in injury_keywords.items():
            for keyword in keywords:
                if keyword in voice_text:
                    return injury
        
        return None
    
    def extract_severity_from_voice(self, voice_text: str) -> Optional[str]:
        """
        Extract severity level from voice input
        
        Args:
            voice_text: Transcribed voice text
        
        Returns:
            Detected severity level
        """
        voice_text = voice_text.lower()
        
        # Severity keywords
        severe_keywords = ["severe", "very bad", "terrible", "critical", "emergency", "urgent"]
        moderate_keywords = ["moderate", "bad", "significant", "serious"]
        mild_keywords = ["mild", "minor", "small", "light", "little"]
        
        for keyword in severe_keywords:
            if keyword in voice_text:
                return "Severe"
        
        for keyword in moderate_keywords:
            if keyword in voice_text:
                return "Moderate"
        
        for keyword in mild_keywords:
            if keyword in voice_text:
                return "Mild"
        
        return None
    
    def extract_body_area_from_voice(self, voice_text: str) -> Optional[str]:
        """
        Extract body area from voice input
        
        Args:
            voice_text: Transcribed voice text
        
        Returns:
            Detected body area
        """
        voice_text = voice_text.lower()
        
        body_areas = [
            "head", "face", "eye", "eyes", "nose", "mouth", "ear", "ears",
            "neck", "shoulder", "shoulders", "arm", "arms", "elbow", "elbows",
            "hand", "hands", "finger", "fingers", "chest", "back", "torso",
            "abdomen", "belly", "stomach", "leg", "legs", "knee", "knees",
            "ankle", "ankles", "foot", "feet", "toe", "toes", "skin"
        ]
        
        for area in body_areas:
            if area in voice_text:
                return area.capitalize()
        
        return None
    
    def parse_injury_from_voice(self, voice_text: str) -> Dict[str, Any]:
        """
        Parse injury information from voice input
        
        Args:
            voice_text: Transcribed voice text
        
        Returns:
            Dictionary with parsed injury information
        """
        return {
            "transcription": voice_text,
            "injury_type": self.extract_injury_type_from_voice(voice_text),
            "severity": self.extract_severity_from_voice(voice_text),
            "body_area": self.extract_body_area_from_voice(voice_text),
            "full_description": voice_text
        }
    
    def is_emergency_from_voice(self, voice_text: str) -> bool:
        """
        Detect emergency keywords in voice input
        
        Args:
            voice_text: Transcribed voice text
        
        Returns:
            True if emergency detected
        """
        voice_text = voice_text.lower()
        emergency_keywords = [
            "emergency", "urgent", "critical", "severe", "call 911",
            "unconscious", "not breathing", "no pulse", "bleeding heavily",
            "choking", "poisoned", "overdose", "heart attack", "stroke"
        ]
        
        for keyword in emergency_keywords:
            if keyword in voice_text:
                return True
        
        return False
    
    def get_voice_input_status(self) -> Dict[str, Any]:
        """Get voice input service status"""
        return {
            "available": self.available,
            "microphone_accessible": self.available,
            "service": "speech-recognition",
            "language": "en-US"
        }

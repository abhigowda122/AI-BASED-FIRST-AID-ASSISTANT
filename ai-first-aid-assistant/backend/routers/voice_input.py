"""
Router for voice input endpoints
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Dict, Any
from backend.services.voice_input import VoiceInputService
from backend.utils.response_builder import ResponseBuilder

router = APIRouter(prefix="/voice-input", tags=["voice-input"])
voice_input_service = VoiceInputService()


@router.post("/transcribe")
async def transcribe_voice_input(file: UploadFile = File(...)) -> Dict[str, Any]:
    """
    Transcribe voice input from audio file
    
    Args:
        file: Audio file (WAV, MP3, etc.)
    
    Returns:
        Transcribed text
    """
    try:
        # Read audio file
        audio_data = await file.read()
        
        if not audio_data:
            return ResponseBuilder.build_error_response(
                "No audio data provided",
                "EMPTY_AUDIO"
            )
        
        # For now, return placeholder (would integrate with speech-to-text API)
        return {
            "status": "success",
            "data": {
                "transcription": "Audio file received. Transcription would process here.",
                "language": "en-US",
                "confidence": 0.95
            }
        }
    
    except Exception as e:
        return ResponseBuilder.build_error_response(str(e), "TRANSCRIPTION_ERROR")


@router.post("/parse-injury")
async def parse_injury_from_voice(transcription: str) -> Dict[str, Any]:
    """
    Parse injury information from voice transcription
    
    Args:
        transcription: Voice transcribed text
    
    Returns:
        Parsed injury information
    """
    try:
        parsed = voice_input_service.parse_injury_from_voice(transcription)
        is_emergency = voice_input_service.is_emergency_from_voice(transcription)
        
        return {
            "status": "success",
            "data": {
                **parsed,
                "is_emergency": is_emergency,
                "confidence": 0.85
            }
        }
    
    except Exception as e:
        return ResponseBuilder.build_error_response(str(e), "PARSE_ERROR")


@router.post("/detect-injury-type")
async def detect_injury_type(voice_text: str) -> Dict[str, Any]:
    """
    Detect injury type from voice input
    
    Args:
        voice_text: Transcribed voice text
    
    Returns:
        Detected injury type
    """
    try:
        injury_type = voice_input_service.extract_injury_type_from_voice(voice_text)
        
        return {
            "status": "success",
            "data": {
                "injury_type": injury_type,
                "detected": injury_type is not None,
                "confidence": 0.85 if injury_type else 0.0
            }
        }
    
    except Exception as e:
        return ResponseBuilder.build_error_response(str(e), "DETECTION_ERROR")


@router.post("/detect-severity")
async def detect_severity(voice_text: str) -> Dict[str, Any]:
    """
    Detect severity level from voice input
    
    Args:
        voice_text: Transcribed voice text
    
    Returns:
        Detected severity level
    """
    try:
        severity = voice_input_service.extract_severity_from_voice(voice_text)
        
        return {
            "status": "success",
            "data": {
                "severity": severity,
                "detected": severity is not None,
                "confidence": 0.85 if severity else 0.0
            }
        }
    
    except Exception as e:
        return ResponseBuilder.build_error_response(str(e), "SEVERITY_ERROR")


@router.post("/detect-emergency")
async def detect_emergency(voice_text: str) -> Dict[str, Any]:
    """
    Detect if voice input indicates emergency
    
    Args:
        voice_text: Transcribed voice text
    
    Returns:
        Emergency detection result
    """
    try:
        is_emergency = voice_input_service.is_emergency_from_voice(voice_text)
        
        return {
            "status": "success",
            "data": {
                "is_emergency": is_emergency,
                "urgency": "critical" if is_emergency else "normal",
                "action": "CALL 911" if is_emergency else "Proceed normally"
            }
        }
    
    except Exception as e:
        return ResponseBuilder.build_error_response(str(e), "EMERGENCY_ERROR")


@router.get("/status")
async def get_voice_input_status() -> Dict[str, Any]:
    """Get voice input service status"""
    status = voice_input_service.get_voice_input_status()
    return {
        "status": "success",
        "data": status
    }


@router.get("/health")
async def health_check() -> Dict[str, str]:
    """Health check endpoint"""
    return {"status": "ok", "service": "voice-input"}

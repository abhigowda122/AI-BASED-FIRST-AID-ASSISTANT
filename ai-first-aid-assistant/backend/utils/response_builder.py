"""
Response builder for structuring API responses
"""
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class FirstAidStep:
    """Data class for a first aid step"""
    order: int
    title: str
    description: str
    warning: Optional[str] = None
    duration: Optional[str] = None


@dataclass
class AnalysisResult:
    """Data class for injury analysis result"""
    injury_type: str
    severity: str
    affected_area: str
    age_group: str
    is_emergency: bool
    first_aid_steps: List[FirstAidStep]
    professional_help: str
    emergency_number: str
    confidence_score: float


class ResponseBuilder:
    """Builder class for constructing API responses"""
    
    @staticmethod
    def build_analysis_response(analysis_result: AnalysisResult) -> Dict[str, Any]:
        """Build analysis response"""
        return {
            "status": "success",
            "timestamp": datetime.now().isoformat(),
            "data": {
                "injury_type": analysis_result.injury_type,
                "severity": analysis_result.severity,
                "affected_area": analysis_result.affected_area,
                "age_group": analysis_result.age_group,
                "is_emergency": analysis_result.is_emergency,
                "confidence_score": analysis_result.confidence_score,
                "first_aid_steps": [asdict(step) for step in analysis_result.first_aid_steps],
                "professional_help": analysis_result.professional_help,
                "emergency_number": analysis_result.emergency_number,
            }
        }
    
    @staticmethod
    def build_error_response(error_message: str, error_code: str = "GENERAL_ERROR") -> Dict[str, Any]:
        """Build error response"""
        return {
            "status": "error",
            "timestamp": datetime.now().isoformat(),
            "error": {
                "code": error_code,
                "message": error_message
            }
        }
    
    @staticmethod
    def build_tts_response(audio_content: bytes, injury_type: str) -> Dict[str, Any]:
        """Build TTS response"""
        return {
            "status": "success",
            "timestamp": datetime.now().isoformat(),
            "data": {
                "injury_type": injury_type,
                "audio": audio_content,
                "format": "mp3"
            }
        }

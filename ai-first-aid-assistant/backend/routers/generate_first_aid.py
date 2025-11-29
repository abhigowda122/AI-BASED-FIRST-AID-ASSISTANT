"""
Router for first aid generation endpoint
"""
from fastapi import APIRouter, HTTPException, Query
from typing import Dict, Any, Optional
from backend.services.generator import GeneratorService
from backend.services.panic_mode import PanicModeService
from backend.services.child_elder_detector import ChildElderDetector
from backend.services.audio_generator import AudioGeneratorService
from backend.utils.response_builder import ResponseBuilder, AnalysisResult, FirstAidStep

router = APIRouter(prefix="/first-aid", tags=["first-aid"])
generator_service = GeneratorService()
panic_service = PanicModeService()
age_detector = ChildElderDetector()
audio_service = AudioGeneratorService()


@router.post("/generate")
async def generate_first_aid(
    injury_type: str,
    severity: str,
    affected_area: Optional[str] = None,
    age_group: str = "adult"
) -> Dict[str, Any]:
    """
    Generate first aid guidance for an injury
    
    Args:
        injury_type: Type of injury
        severity: Severity level (mild, moderate, severe)
        affected_area: Affected body area
        age_group: Age group of patient
    
    Returns:
        First aid guidance
    """
    try:
        print(f"[DEBUG] Generating first aid for: {injury_type}, severity: {severity}, area: {affected_area}")
        
        # Check if emergency
        is_emergency = panic_service.is_emergency(injury_type, severity)
        
        # Generate first aid steps
        steps = generator_service.generate_first_aid_steps(injury_type, severity, age_group)
        print(f"[DEBUG] Got {len(steps)} steps from generator")
        
        # Get professional help guidance
        professional_help = generator_service.generate_professional_help_info(injury_type, severity)
        print(f"[DEBUG] Got professional help info: {professional_help[:50] if professional_help else 'None'}...")
        
        # Get age-appropriate guidance
        age_guidance = age_detector.get_age_appropriate_guidance(age_group, injury_type)
        
        # Build response
        result = AnalysisResult(
            injury_type=injury_type,
            severity=severity,
            affected_area=affected_area or "Unknown",
            age_group=age_group,
            is_emergency=is_emergency,
            first_aid_steps=steps,
            professional_help=professional_help,
            emergency_number="911",
            confidence_score=0.85
        )
        
        response = ResponseBuilder.build_analysis_response(result)
        print(f"[DEBUG] Built response with status: {response.get('status')}")
        
        # Add emergency info if needed
        if is_emergency:
            emergency_instructions = panic_service.get_emergency_instructions(injury_type)
            response["data"]["emergency"] = emergency_instructions
        
        # Add age-specific guidance
        response["data"]["age_guidance"] = age_guidance
        
        print(f"[DEBUG] Final response: first_aid_steps count = {len(response['data'].get('first_aid_steps', []))}")
        return response
    
    except Exception as e:
        print(f"[ERROR] First aid generation error: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        return ResponseBuilder.build_error_response(
            str(e),
            "GENERATION_ERROR"
        )


@router.get("/emergency/{injury_type}")
async def get_emergency_guidance(injury_type: str) -> Dict[str, Any]:
    """
    Get emergency guidance for a specific injury
    
    Args:
        injury_type: Type of injury
    
    Returns:
        Emergency guidance
    """
    try:
        instructions = panic_service.get_emergency_instructions(injury_type)
        return {
            "status": "success",
            "data": instructions
        }
    except Exception as e:
        return ResponseBuilder.build_error_response(str(e), "EMERGENCY_ERROR")


@router.post("/audio")
async def generate_audio(
    injury_type: str,
    first_aid_text: str = Query(...)
) -> Dict[str, Any]:
    """
    Generate audio guidance for first aid
    
    Args:
        injury_type: Type of injury
        first_aid_text: First aid text to convert to speech
    
    Returns:
        Audio data
    """
    try:
        audio_data = audio_service.generate_audio(first_aid_text)
        
        if audio_data:
            return {
                "status": "success",
                "data": {
                    "injury_type": injury_type,
                    "audio_format": "mp3",
                    "audio_size": len(audio_data)
                }
            }
        else:
            return ResponseBuilder.build_error_response(
                "Audio generation failed",
                "AUDIO_ERROR"
            )
    except Exception as e:
        return ResponseBuilder.build_error_response(str(e), "AUDIO_ERROR")


@router.get("/prevention/{injury_type}")
async def get_prevention_tips(injury_type: str) -> Dict[str, Any]:
    """
    Get prevention tips for an injury type
    
    Args:
        injury_type: Type of injury
    
    Returns:
        Prevention tips
    """
    try:
        tips = generator_service.generate_prevention_tips(injury_type)
        return {
            "status": "success",
            "data": {
                "injury_type": injury_type,
                "prevention_tips": tips
            }
        }
    except Exception as e:
        return ResponseBuilder.build_error_response(str(e), "PREVENTION_ERROR")


@router.get("/health")
async def health_check() -> Dict[str, str]:
    """Health check endpoint"""
    return {"status": "ok", "service": "first-aid-generator"}

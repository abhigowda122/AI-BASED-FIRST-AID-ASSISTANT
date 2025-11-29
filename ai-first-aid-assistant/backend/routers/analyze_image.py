"""
Router for image analysis endpoint
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Dict, Any
import os
import tempfile
import time
from backend.services.gemini_vision import GeminiVisionService
from backend.services.child_elder_detector import ChildElderDetector
from backend.utils.file_utils import is_image_file, save_uploaded_file, cleanup_temp_files
from backend.utils.response_builder import ResponseBuilder

router = APIRouter(prefix="/analyze", tags=["analysis"])
vision_service = GeminiVisionService()
age_detector = ChildElderDetector()


@router.post("/image")
async def analyze_image(file: UploadFile = File(...), age_group: str = None) -> Dict[str, Any]:
    """
    Analyze injury image and detect type and severity
    
    Args:
        file: Uploaded image file
        age_group: Optional age group of patient
    
    Returns:
        Analysis results
    """
    temp_path = None
    try:
        # Validate file
        if not is_image_file(file.filename):
            raise HTTPException(
                status_code=400,
                detail="Invalid file type. Only image files are allowed."
            )
        
        # Save uploaded file
        content = await file.read()
        temp_path = save_uploaded_file(content, file.filename)
        
        # Analyze image
        analysis_result = vision_service.analyze_injury_image(temp_path)
        
        # Detect age group if not provided
        if not age_group:
            age_group = age_detector.detect_age_group(
                analysis_result.get("affected_area", ""),
                analysis_result.get("characteristics", "")
            )
        
        # Add age group to result
        analysis_result["age_group"] = age_group
        
        return {
            "status": "success",
            "data": analysis_result
        }
    
    except HTTPException:
        raise
    except Exception as e:
        return ResponseBuilder.build_error_response(
            str(e),
            "IMAGE_ANALYSIS_ERROR"
        )
    finally:
        # Cleanup temp file if it exists
        if temp_path and os.path.exists(temp_path):
            try:
                time.sleep(0.1)  # Give the file time to be released
                os.remove(temp_path)
            except Exception:
                pass  # Silently fail if cleanup has issues


@router.get("/health")
async def health_check() -> Dict[str, str]:
    """Health check endpoint"""
    return {"status": "ok", "service": "image-analyzer"}


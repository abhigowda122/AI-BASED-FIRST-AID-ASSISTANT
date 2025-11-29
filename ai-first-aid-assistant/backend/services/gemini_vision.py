"""
Gemini Vision API service for image analysis
"""
import google.generativeai as genai
from typing import Dict, Any, Optional
from config.settings import GEMINI_API_KEY, GEMINI_MODEL


class GeminiVisionService:
    """Service for analyzing images using Gemini Vision API"""
    
    def __init__(self):
        """Initialize Gemini API"""
        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel(GEMINI_MODEL)
    
    def analyze_injury_image(self, image_path: str) -> Dict[str, Any]:
        """
        Analyze injury image using Gemini Vision
        
        Args:
            image_path: Path to the image file
        
        Returns:
            Dictionary with analysis results
        """
        try:
            image_data = self._load_image(image_path)
            
            prompt = """Analyze this medical image and provide:
1. Type of injury (e.g., cut, burn, fracture, etc.)
2. Severity assessment (mild, moderate, severe)
3. Affected body area
4. Visible symptoms
5. Estimated injury characteristics

Format your response as JSON with these fields:
{
    "injury_type": "...",
    "severity": "...",
    "affected_area": "...",
    "symptoms": ["..."],
    "characteristics": "...",
    "confidence_score": 0.0-1.0
}"""
            
            # Use the new API format
            response = self.model.generate_content([
                prompt,
                {
                    "mime_type": image_data["mime_type"],
                    "data": image_data["data"]
                }
            ])
            result = self._parse_response(response.text)
            
            return result
        
        except Exception as e:
            raise Exception(f"Error analyzing image: {str(e)}")
    
    def _load_image(self, image_path: str):
        """Load image from file"""
        with open(image_path, "rb") as img_file:
            image_data = img_file.read()
        
        # Determine MIME type from file extension
        extension = image_path.lower().split(".")[-1]
        mime_types = {
            "jpg": "image/jpeg",
            "jpeg": "image/jpeg",
            "png": "image/png",
            "gif": "image/gif",
            "webp": "image/webp"
        }
        mime_type = mime_types.get(extension, "image/jpeg")
        
        # Return image data directly for the model
        return {
            "mime_type": mime_type,
            "data": image_data
        }
    
    def _parse_response(self, response_text: str) -> Dict[str, Any]:
        """Parse Gemini response to structured format"""
        import json
        import re
        
        # Extract JSON from response
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        
        if json_match:
            try:
                return json.loads(json_match.group())
            except json.JSONDecodeError:
                pass
        
        # Fallback response if parsing fails
        return {
            "injury_type": "Unknown",
            "severity": "Unknown",
            "affected_area": "Unknown",
            "symptoms": [],
            "characteristics": response_text,
            "confidence_score": 0.5
        }
    
    def describe_injury(self, injury_type: str, severity: str) -> str:
        """
        Get detailed description of an injury
        
        Args:
            injury_type: Type of injury
            severity: Severity level
        
        Returns:
            Detailed description
        """
        prompt = f"""Provide a brief but informative description of a {severity} {injury_type} injury.
Include what it looks like and initial observations. Keep it under 100 words."""
        
        response = self.model.generate_content(prompt)
        return response.text

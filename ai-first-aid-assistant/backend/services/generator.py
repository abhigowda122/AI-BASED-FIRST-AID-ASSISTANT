"""
Generator service for creating first aid guidance
"""
from typing import List, Dict, Any, Optional
from backend.utils.response_builder import FirstAidStep, AnalysisResult
from backend.services.rag_engine import RAGEngine
import google.generativeai as genai
from config.settings import GEMINI_API_KEY, GEMINI_MODEL


class GeneratorService:
    """Service for generating first aid guidance"""
    
    def __init__(self):
        """Initialize generator service"""
        genai.configure(api_key=GEMINI_API_KEY)
        self.model = genai.GenerativeModel(GEMINI_MODEL)
        self.rag_engine = RAGEngine()
    
    def generate_first_aid_steps(self, injury_type: str, severity: str, age_group: str = "adult") -> List[FirstAidStep]:
        """
        Generate first aid steps for an injury
        
        Args:
            injury_type: Type of injury
            severity: Severity level
            age_group: Age group of patient
        
        Returns:
            List of first aid steps
        """
        try:
            # Get knowledge base info
            knowledge = self.rag_engine.retrieve_relevant_info(injury_type, top_k=2)
            knowledge_context = "\n".join(knowledge) if knowledge else ""
            
            prompt = f"""Based on the following injury information, generate clear, actionable first aid steps.

Injury Type: {injury_type}
Severity: {severity}
Patient Age Group: {age_group}

Knowledge Base Reference:
{knowledge_context}

Please provide 4-6 clear, numbered first aid steps. For each step provide:
1. Step number and title
2. Detailed description
3. Any warnings (if applicable)
4. Expected duration

Format as JSON array of objects with fields: order, title, description, warning, duration"""
            
            response = self.model.generate_content(prompt)
            steps = self._parse_steps(response.text)
            print(f"[DEBUG] Generated {len(steps)} first aid steps for {injury_type}")
            return steps
        except Exception as e:
            print(f"[ERROR] Error generating first aid steps: {type(e).__name__}: {str(e)}")
            return self._get_fallback_steps(injury_type)
    
    def generate_emergency_guidance(self, injury_type: str) -> str:
        """
        Generate emergency guidance for severe injuries
        
        Args:
            injury_type: Type of injury
        
        Returns:
            Emergency guidance text
        """
        prompt = f"""Provide urgent emergency guidance for a {injury_type} injury.
Format as clear, actionable steps. Start with calling emergency services."""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"For {injury_type}, call emergency services (911) immediately."
    
    def generate_professional_help_info(self, injury_type: str, severity: str) -> str:
        """
        Generate information about when to seek professional help
        
        Args:
            injury_type: Type of injury
            severity: Severity level
        
        Returns:
            Professional help guidance
        """
        prompt = f"""When should someone seek professional medical help for a {severity} {injury_type}?
Provide clear criteria for when to visit an ER, urgent care, or doctor."""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return "Seek professional medical help if symptoms persist or worsen."
    
    def generate_prevention_tips(self, injury_type: str) -> List[str]:
        """
        Generate prevention tips for an injury type
        
        Args:
            injury_type: Type of injury
        
        Returns:
            List of prevention tips
        """
        prompt = f"""List 5 practical prevention tips for {injury_type} injuries."""
        
        try:
            response = self.model.generate_content(prompt)
            tips = response.text.split('\n')
            return [tip.strip() for tip in tips if tip.strip()][:5]
        except Exception as e:
            return ["Stay aware of your surroundings", "Follow safety guidelines"]
    
    def _parse_steps(self, response_text: str) -> List[FirstAidStep]:
        """Parse steps from Gemini response"""
        import json
        import re
        
        try:
            # Try to extract JSON
            json_match = re.search(r'\[.*\]', response_text, re.DOTALL)
            if json_match:
                steps_data = json.loads(json_match.group())
                steps = []
                for item in steps_data:
                    step = FirstAidStep(
                        order=item.get('order', 0),
                        title=item.get('title', ''),
                        description=item.get('description', ''),
                        warning=item.get('warning'),
                        duration=item.get('duration')
                    )
                    steps.append(step)
                return steps
        except (json.JSONDecodeError, ValueError):
            pass
        
        return self._get_fallback_steps("injury")
    
    def _get_fallback_steps(self, injury_type: str) -> List[FirstAidStep]:
        """Return fallback first aid steps"""
        return [
            FirstAidStep(
                order=1,
                title="Assess Situation",
                description="Check if the area is safe and identify the type of injury",
                warning="Ensure your own safety first",
                duration="10-15 seconds"
            ),
            FirstAidStep(
                order=2,
                title="Call for Help",
                description="Contact emergency services or medical professional if needed",
                warning="Do not delay in severe cases",
                duration="Immediate"
            ),
            FirstAidStep(
                order=3,
                title="Provide Comfort",
                description="Keep the person calm, comfortable, and in a safe position",
                warning="Do not move unnecessarily if spinal injury is suspected",
                duration="Ongoing"
            ),
            FirstAidStep(
                order=4,
                title="Monitor Condition",
                description="Watch for changes in vital signs and symptoms",
                warning="Be prepared to perform CPR if needed",
                duration="Continuous"
            )
        ]

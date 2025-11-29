"""
Panic mode service for emergency situations
"""
from typing import Dict, List, Any


class PanicModeService:
    """Service to handle panic mode for emergency situations"""
    
    EMERGENCY_CONTACTS = {
        "US": {
            "emergency": "911",
            "poison_control": "1-800-222-1222"
        },
        "UK": {
            "emergency": "999",
            "non_emergency": "111"
        },
        "EU": {
            "emergency": "112"
        },
        "Australia": {
            "emergency": "000",
            "poison_control": "131 126"
        }
    }
    
    EMERGENCY_CONDITIONS = [
        "severe bleeding",
        "unconsciousness",
        "chest pain",
        "difficulty breathing",
        "severe burns",
        "choking",
        "anaphylaxis",
        "stroke",
        "heart attack",
        "poisoning"
    ]
    
    def is_emergency(self, injury_type: str, severity: str) -> bool:
        """
        Determine if situation is an emergency
        
        Args:
            injury_type: Type of injury
            severity: Severity level
        
        Returns:
            True if emergency, False otherwise
        """
        injury_lower = injury_type.lower()
        
        # Check if it's a critical condition
        is_critical = any(condition in injury_lower for condition in self.EMERGENCY_CONDITIONS)
        
        # Check severity
        is_severe = severity.lower() in ["severe", "critical", "life-threatening"]
        
        return is_critical or is_severe
    
    def get_emergency_instructions(self, injury_type: str) -> Dict[str, Any]:
        """
        Get emergency instructions for severe injuries
        
        Args:
            injury_type: Type of injury
        
        Returns:
            Emergency instructions
        """
        injury_lower = injury_type.lower()
        
        instructions = {
            "status": "EMERGENCY",
            "immediate_action": "Call emergency services immediately",
            "emergency_number": "911",
            "steps": [],
            "do_not": [],
            "monitor": []
        }
        
        if "bleeding" in injury_lower:
            instructions["steps"] = [
                "Call emergency services immediately",
                "Apply direct pressure with cloth",
                "Apply tourniquet above wound if bleeding severe",
                "Elevate wound above heart if possible",
                "Do not remove cloth"
            ]
            instructions["monitor"] = [
                "Pulse rate",
                "Breathing rate",
                "Level of consciousness",
                "Amount of bleeding"
            ]
            instructions["do_not"] = [
                "Remove embedded objects",
                "Remove blood-soaked cloth",
                "Give food or drink"
            ]
        
        elif "burn" in injury_lower:
            instructions["steps"] = [
                "Remove from heat source",
                "Cool burn with water for 15-20 minutes",
                "Remove jewelry and tight clothing",
                "Cover with clean, dry cloth"
            ]
            instructions["do_not"] = [
                "Apply ice directly",
                "Pop blisters",
                "Apply ointments or butter",
                "Remove stuck clothing"
            ]
        
        elif "choking" in injury_lower:
            instructions["steps"] = [
                "Encourage coughing",
                "Perform Heimlich maneuver",
                "Back blows if ineffective",
                "Call emergency if not resolved in seconds"
            ]
            instructions["monitor"] = [
                "Ability to breathe",
                "Skin color",
                "Level of consciousness"
            ]
        
        elif "unconscious" in injury_lower:
            instructions["steps"] = [
                "Check responsiveness",
                "Call emergency services",
                "Check breathing",
                "Place in recovery position",
                "Begin CPR if no breathing"
            ]
            instructions["monitor"] = [
                "Pulse",
                "Breathing",
                "Pupils",
                "Any injuries"
            ]
        
        elif "chest pain" in injury_lower or "heart" in injury_lower:
            instructions["steps"] = [
                "Call emergency services immediately",
                "Have person sit down",
                "Loosen tight clothing",
                "Give aspirin if available (chew, not swallow)",
                "Begin CPR if they collapse"
            ]
            instructions["do_not"] = [
                "Move the person unnecessarily",
                "Let them refuse help",
                "Delay calling emergency"
            ]
        
        elif "stroke" in injury_lower:
            instructions["steps"] = [
                "Note time symptoms started",
                "Call emergency services immediately",
                "Keep person calm",
                "Do not give food or drink",
                "Monitor facial drooping, arm weakness, speech"
            ]
            instructions["do_not"] = [
                "Give food or drink",
                "Move the person",
                "Delay calling emergency (time is critical)"
            ]
        
        elif "anaphylaxis" in injury_lower or "allergic" in injury_lower:
            instructions["steps"] = [
                "Call emergency services immediately",
                "Use EpiPen if available",
                "Have person lie down",
                "Loosen tight clothing",
                "Monitor breathing"
            ]
            instructions["do_not"] = [
                "Give food or drink",
                "Delay medication",
                "Leave person alone"
            ]
        
        return instructions
    
    def get_emergency_contact(self, country: str = "US") -> Dict[str, str]:
        """
        Get emergency contacts for a country
        
        Args:
            country: Country code
        
        Returns:
            Emergency contact information
        """
        return self.EMERGENCY_CONTACTS.get(country, self.EMERGENCY_CONTACTS["US"])
    
    def format_panic_response(self, injury_type: str, severity: str) -> str:
        """
        Format a clear, urgent response for panic situations
        
        Args:
            injury_type: Type of injury
            severity: Severity level
        
        Returns:
            Formatted urgent response
        """
        if not self.is_emergency(injury_type, severity):
            return ""
        
        return f"""
🚨 EMERGENCY - CALL 911 IMMEDIATELY 🚨

Injury: {injury_type.upper()}
Severity: {severity.upper()}

IMMEDIATE ACTIONS:
1. CALL 911 NOW - Do not delay
2. Keep the person calm and comfortable
3. Follow the emergency instructions below
4. Monitor vital signs

Be ready to provide:
- Location
- Type of injury
- Patient's condition
- Any relevant medical history
"""

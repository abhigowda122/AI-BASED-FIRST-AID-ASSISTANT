"""
Child and Elder detector service
"""
from typing import Dict, Any


class ChildElderDetector:
    """Service to determine age group and provide age-appropriate guidance"""
    
    AGE_GROUPS = {
        "infant": {"min": 0, "max": 1},
        "toddler": {"min": 1, "max": 3},
        "child": {"min": 3, "max": 12},
        "adolescent": {"min": 12, "max": 18},
        "adult": {"min": 18, "max": 65},
        "elder": {"min": 65, "max": 150}
    }
    
    def detect_age_group(self, visual_indicators: str, context: str = "") -> str:
        """
        Detect age group from visual indicators or context
        
        Args:
            visual_indicators: Description of physical characteristics
            context: Additional context information
        
        Returns:
            Detected age group
        """
        # Simple heuristics-based detection
        indicators_lower = (visual_indicators + " " + context).lower()
        
        if any(word in indicators_lower for word in ["baby", "infant", "newborn"]):
            return "infant"
        elif any(word in indicators_lower for word in ["toddler", "small child"]):
            return "toddler"
        elif any(word in indicators_lower for word in ["child", "kid", "young"]):
            return "child"
        elif any(word in indicators_lower for word in ["teen", "adolescent", "teenager"]):
            return "adolescent"
        elif any(word in indicators_lower for word in ["elder", "elderly", "senior", "old"]):
            return "elder"
        else:
            return "adult"
    
    def get_age_appropriate_guidance(self, age_group: str, injury_type: str) -> Dict[str, Any]:
        """
        Get age-appropriate first aid guidance
        
        Args:
            age_group: Age group of the patient
            injury_type: Type of injury
        
        Returns:
            Age-appropriate guidance
        """
        guidance = {
            "age_group": age_group,
            "special_considerations": [],
            "modified_procedures": [],
            "warnings": []
        }
        
        # Age-specific guidance
        if age_group in ["infant", "toddler"]:
            guidance["special_considerations"].extend([
                "Use gentle handling",
                "Prevent shock by keeping warm",
                "Monitor breathing closely",
                "Have emergency numbers ready"
            ])
            guidance["warnings"].extend([
                "Infants and toddlers can't communicate their pain effectively",
                "Risk of dehydration is higher",
                "Do not give oral medications without medical guidance"
            ])
        
        elif age_group == "child":
            guidance["special_considerations"].extend([
                "Keep child calm and reassured",
                "Explain procedures in simple terms",
                "Avoid unnecessary exposure",
                "Consider comfort items (favorite toy, caregiver)"
            ])
        
        elif age_group == "elder":
            guidance["special_considerations"].extend([
                "Move slowly to prevent falls",
                "Be aware of medication interactions",
                "Check for chronic conditions",
                "Monitor blood pressure and heart rate",
                "Ensure adequate hydration"
            ])
            guidance["warnings"].extend([
                "Elders may have delayed pain responses",
                "Higher risk of complications from injuries",
                "May be on multiple medications"
            ])
        
        return guidance
    
    def modify_dosage(self, age_group: str, standard_dosage: str) -> str:
        """
        Provide age-appropriate dosage modifications
        
        Args:
            age_group: Age group
            standard_dosage: Standard adult dosage
        
        Returns:
            Modified dosage recommendation
        """
        dosage_multipliers = {
            "infant": 0.1,
            "toddler": 0.25,
            "child": 0.5,
            "adolescent": 0.75,
            "adult": 1.0,
            "elder": 1.0  # Often same as adult, depends on medication
        }
        
        multiplier = dosage_multipliers.get(age_group, 1.0)
        
        if multiplier != 1.0:
            return f"Adjust dose to {int(multiplier * 100)}% of standard dosage. Consult pediatrician or pharmacist."
        
        return standard_dosage

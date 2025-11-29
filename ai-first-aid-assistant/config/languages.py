"""
Language configuration and translations for multi-language support
"""

LANGUAGES = {
    "en": "English",
    "kn": "ಕನ್ನಡ"
}

TRANSLATIONS = {
    "en": {
        # Navigation and tabs
        "home": "Home",
        "image_analysis": "Image Analysis",
        "voice_input": "Voice Input",
        "about": "About",
        "find_doctor": "Find Doctor",
        "find_doctors": "Find Doctors/Specialists",
        
        # Common buttons
        "record": "Record Voice",
        "upload": "Upload Audio",
        "type": "Type Instead",
        "confirm": "Confirm & Continue",
        "retry": "Retry",
        "cancel": "Cancel",
        "emergency": "Emergency",
        "back": "Back",
        "next": "Next",
        "analyze": "Analyze",
        "save": "Save",
        
        # Voice Input Page
        "voice_input_title": "🎤 Voice Input",
        "record_injury": "🎤 Record Injury",
        "type_injury": "📝 Type Instead",
        "upload_audio": "📁 Upload Audio",
        "emergency_button": "🔴 I'm in Emergency!",
        "quick_actions": "🚀 Quick Actions",
        
        # Recording and transcription
        "record_description": "Describe your injury by recording audio or uploading a file",
        "transcribing": "🔄 Transcribing audio...",
        "transcription_complete": "✅ Transcription complete!",
        "could_not_transcribe": "❌ Could not transcribe audio",
        "speak_clearly": "❌ Could not understand audio. Please speak more clearly and try again.",
        
        # Injury Analysis
        "injury_analysis": "📋 Injury Information",
        "injury_type": "Injury Type",
        "severity": "Severity",
        "status": "Status",
        "affected_area": "📍 Affected Area",
        "transcription": "📄 Full Transcription",
        "analysis": "📋 Analysis",
        
        # First Aid Guidance
        "getting_guidance": "Getting first aid guidance...",
        "first_aid_guidance": "🏥 First Aid Guidance",
        "steps_follow": "#### Steps to Follow:",
        "step": "Step",
        "duration": "⏱️ Duration",
        "warning": "⚠️",
        "professional_help": "👨‍⚕️ **When to Seek Professional Help:**",
        "no_steps_available": "No first aid steps available at this time.",
        "unexpected_format": "Unexpected response format from guidance service",
        "error_getting_guidance": "❌ Error getting guidance",
        
        # Emergency
        "emergency_detected": "🚨 EMERGENCY DETECTED!",
        "call_911": "☎️ CALL 911",
        "get_emergency_guidance": "🚑 Get Emergency Guidance",
        "emergency_guidance": "📋 Emergency Guidance",
        "please_call_911": "⚠️ Please call 911 immediately!",
        
        # Session state
        "record_another": "🔄 Record Another",
        "back_to_menu": "🏠 Back to Menu",
        
        # Image Analysis
        "upload_image": "Upload an image for analysis",
        "image_uploaded": "Image uploaded successfully",
        "analyzing_image": "Analyzing image...",
        "analysis_result": "Analysis Result",
        
        # Common messages
        "confirm_proceed": "✅ Confirm & Proceed",
        "not_specified": "Not specified",
        "unknown": "Unknown",
        "normal": "Normal",
        "submit": "Submit",
        
        # Hospital Locator
        "find_hospitals": "Find Nearby Hospitals",
        "enter_location": "📍 Enter your location to find nearest medical facilities",
        "use_location": "📌 Use My Location",
        "search_radius": "Search radius (km)",
        "finding_hospitals": "🔍 Finding nearby hospitals...",
        "hospital_type": "Type",
        "hospital_distance": "Distance",
        "hospital_phone": "📞 Phone",
        "hospital_hours": "⏰ Hours",
        "hospital_organization": "Organization",
        "hospital_website": "🌐 Website",
        "hospital_map": "🗺️ Map",
        "hospital_navigate": "📍 Navigate",
        "hospital_coordinates": "Coordinates",
        "no_hospitals_found": "⚠️ No hospitals found. Please try a different location or increase the search radius.",
        "hospitals_found": "Found",
        "facilities": "facilities",
        "km_away": "km away",
    },
    
    "kn": {
        # Navigation and tabs
        "home": "ಹೋಮ್",
        "image_analysis": "ಚಿತ್ರ ವಿಶ್ಲೇಷಣೆ",
        "voice_input": "ಧ್ವನಿ ಇನ್‌ಪುಟ್",
        "about": "ಕುರಿತು",
        "find_doctor": "ವೈದ್ಯ ಹುಡುಕಿ",
        "find_doctors": "ವೈದ್ಯರು/ವಿಶೇಷಜ್ಞರನ್ನು ಹುಡುಕಿ",
        
        # Common buttons
        "record": "ಧ್ವನಿ ರೆಕಾರ್ಡ್ ಮಾಡಿ",
        "upload": "ಆಡಿಯೋ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ",
        "type": "ಪಾಠ್ಯವಾಗಿ ಟೈಪ್ ಮಾಡಿ",
        "confirm": "ದೃಢೀಕರಣ ಮತ್ತು ಮುಂದುವರಿ",
        "retry": "ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ",
        "cancel": "ರದ್ದುಮಾಡಿ",
        "emergency": "ತುರ್ತ",
        "back": "ಹಿಂದಿರುಗಿ",
        "next": "ಮುಂದಿನ",
        "analyze": "ವಿಶ್ಲೇಷಣೆ",
        "save": "ಉಳಿಸಿ",
        
        # Voice Input Page
        "voice_input_title": "🎤 ಧ್ವನಿ ಇನ್‌ಪುಟ್",
        "record_injury": "🎤 ಸ್ವರಾಘಾತ ರೆಕಾರ್ಡ್ ಮಾಡಿ",
        "type_injury": "📝 ಬದಲಿಗೆ ಟೈಪ್ ಮಾಡಿ",
        "upload_audio": "📁 ಆಡಿಯೋ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ",
        "emergency_button": "🔴 ನನಗೆ ತುರ್ತ!",
        "quick_actions": "🚀 ತ್ವರಿತ ಕ್ರಿಯೆಗಳು",
        
        # Recording and transcription
        "record_description": "ಆಡಿಯೋ ರೆಕಾರ್ಡಿಂಗ್ ಅಥವಾ ಫೈಲ್ ಅಪ್‌ಲೋಡ್ ಮಾಡುವ ಮೂಲಕ ನಿಮ್ಮ ಸ್ವರಾಘಾತವನ್ನು ವಿವರಿಸಿ",
        "transcribing": "🔄 ಆಡಿಯೋ ಪ್ರತಿಲೇಖನ ಮಾಡಲಾಗುತ್ತಿದೆ...",
        "transcription_complete": "✅ ಪ್ರತಿಲೇಖನ ಪೂರ್ಣ!",
        "could_not_transcribe": "❌ ಆಡಿಯೋ ಪ್ರತಿಲೇಖನ ಮಾಡಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ",
        "speak_clearly": "❌ ಆಡಿಯೋ ಅರ್ಥ ಮಾಡಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ದಯವಿಟ್ಟು ಸ್ಪಷ್ಟವಾಗಿ ಮಾತನಾಡಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.",
        
        # Injury Analysis
        "injury_analysis": "📋 ಸ್ವರಾಘಾತ ಮಾಹಿತಿ",
        "injury_type": "ಸ್ವರಾಘಾತ ಪ್ರಕಾರ",
        "severity": "ತೀವ್ರತೆ",
        "status": "ಸ್ಥಿತಿ",
        "affected_area": "📍 ಪ್ರಭಾವಿತ ಪ್ರದೇಶ",
        "transcription": "📄 ಸಂಪೂರ್ಣ ಪ್ರತಿಲೇಖನ",
        "analysis": "📋 ವಿಶ್ಲೇಷಣೆ",
        
        # First Aid Guidance
        "getting_guidance": "ಪ್ರಥಮ ಸಹಾಯ ಮಾರ್ಗದರ್ಶನ ಪಡೆಯುತ್ತಿದೆ...",
        "first_aid_guidance": "🏥 ಪ್ರಥಮ ಸಹಾಯ ಮಾರ್ಗದರ್ಶನ",
        "steps_follow": "#### ಅನುಸರಿಸಿ ಹಂತಗಳು:",
        "step": "ಹಂತ",
        "duration": "⏱️ ಅವಧಿ",
        "warning": "⚠️",
        "professional_help": "👨‍⚕️ **ವೃತ್ತಿಪರ ಸಹಾಯ ಎಂದು ಪರಿಗಣಿಸುವುದು ಎಂದು:**",
        "no_steps_available": "ಈ ಸಮಯದಲ್ಲಿ ಪ್ರಥಮ ಸಹಾಯ ಹಂತಗಳು ಲಭ್ಯವಿಲ್ಲ.",
        "unexpected_format": "ಮಾರ್ಗದರ್ಶನ ಸೇವೆಯಿಂದ ಅನಿರೀಕ್ಷಿತ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ವರೂಪ",
        "error_getting_guidance": "❌ ಮಾರ್ಗದರ್ಶನ ಪಡೆಯುವಲ್ಲಿ ದೋಷ",
        
        # Emergency
        "emergency_detected": "🚨 ತುರ್ತ ಸ್ಥಿತಿ ಕಂಡುಬಂದಿದೆ!",
        "call_911": "☎️ 911 ಕರೆ ಮಾಡಿ",
        "get_emergency_guidance": "🚑 ತುರ್ತ ಮಾರ್ಗದರ್ಶನ ಪಡೆಯಿರಿ",
        "emergency_guidance": "📋 ತುರ್ತ ಮಾರ್ಗದರ್ಶನ",
        "please_call_911": "⚠️ ದಯವಿಟ್ಟು ತಕ್ಷಣ 911 ಕರೆ ಮಾಡಿ!",
        
        # Session state
        "record_another": "🔄 ಮತ್ತೆ ರೆಕಾರ್ಡ್ ಮಾಡಿ",
        "back_to_menu": "🏠 ಮೆನುವಿಗೆ ಹಿಂದಿರುಗಿ",
        
        # Image Analysis
        "upload_image": "ವಿಶ್ಲೇಷಣೆಗಾಗಿ ಚಿತ್ರ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ",
        "image_uploaded": "ಚಿತ್ರ ಯಶಸ್ವಿಯಾಗಿ ಅಪ್‌ಲೋಡ್ ಆಯಿತು",
        "analyzing_image": "ಚಿತ್ರ ವಿಶ್ಲೇಷಣ ಮಾಡಲಾಗುತ್ತಿದೆ...",
        "analysis_result": "ವಿಶ್ಲೇಷಣೆ ಫಲಿತಾಂಶ",
        
        # Common messages
        "confirm_proceed": "✅ ದೃಢೀಕರಣ ಮತ್ತು ಮುಂದುವರಿ",
        "not_specified": "ನಿರ್ದಿಷ್ಟಗೊಳಿಸಲಾಗಿಲ್ಲ",
        "unknown": "ಅಜ್ಞಾತ",
        "normal": "ಸಾಮಾನ್ಯ",
        "submit": "ಸಲ್ಲಿಸಿ",
        
        # Hospital Locator
        "find_hospitals": "ಹತ್ತಿರದ ರೋಗಾಲಯಗಳು ಹುಡುಕಿ",
        "enter_location": "📍 ಹತ್ತಿರದ ವೈದ್ಯಕೀಯ ಸೌಲಭ್ಯ ಹುಡುಕಲು ನಿಮ್ಮ ಸ್ಥಳ ನಮೂದಿಸಿ",
        "use_location": "📌 ನನ್ನ ಸ್ಥಳವನ್ನು ಬಳಸಿ",
        "search_radius": "ಹುಡುಕಿ ವ್ಯಾಸಾರ್ಧ (ಕಿ.ಮೀ)",
        "finding_hospitals": "🔍 ಹತ್ತಿರದ ರೋಗಾಲಯಗಳು ಹುಡುಕುತ್ತಿದೆ...",
        "hospital_type": "ಪ್ರಕಾರ",
        "hospital_distance": "ದೂರ",
        "hospital_phone": "📞 ಫೋನ್",
        "hospital_hours": "⏰ ಸಮಯ",
        "hospital_organization": "ಸಂಸ್ಥೆ",
        "hospital_website": "🌐 ವೆಬ್‌ಸೈಟ್",
        "hospital_map": "🗺️ ನಕ್ಷೆ",
        "hospital_navigate": "📍 ನ್ಯಾವಿಗೇಟ್ ಮಾಡಿ",
        "hospital_coordinates": "ನಿರ್ದೇಶಾಂಕಗಳು",
        "no_hospitals_found": "⚠️ ರೋಗಾಲಯ ಕಂಡುಬಂದಿಲ್ಲ. ದಯವಿಟ್ಟು ಬೇರೆ ಸ್ಥಳ ಪ್ರಯತ್ನಿಸಿ ಅಥವಾ ಹುಡುಕುವ ವ್ಯಾಸಾರ್ಧ ಹೆಚ್ಚಿಸಿ.",
        "hospitals_found": "ಕಂಡುಬಂದಿದೆ",
        "facilities": "ಸೌಲಭ್ಯಗಳು",
        "km_away": "ಕಿ.ಮೀ ದೂರ",
    }
}

def get_translation(language: str, key: str, default: str = None) -> str:
    """Get translation for a key in the specified language"""
    if language not in TRANSLATIONS:
        language = "en"
    
    if key in TRANSLATIONS[language]:
        return TRANSLATIONS[language][key]
    
    return default or key

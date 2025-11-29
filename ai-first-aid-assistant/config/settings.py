"""
Configuration settings for AI First Aid Assistant
"""
import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyDum5wQ8PydeGE-rsvIyiWJMSua9rjsDqs")
GEMINI_MODEL = "gemini-2.5-flash"

# Backend Configuration
BACKEND_HOST = os.getenv("BACKEND_HOST", "0.0.0.0")
BACKEND_PORT = int(os.getenv("BACKEND_PORT", 8000))
DEBUG = os.getenv("DEBUG", "True").lower() == "true"

# Frontend Configuration
FRONTEND_HOST = os.getenv("FRONTEND_HOST", "0.0.0.0")
FRONTEND_PORT = int(os.getenv("FRONTEND_PORT", 8501))
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

# File Upload Configuration
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "gif", "webp"}

# TTS Configuration
TTS_LANGUAGE = "en"
TTS_SPEED = 1.0

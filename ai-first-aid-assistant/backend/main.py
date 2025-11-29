"""
Main FastAPI application for AI First Aid Assistant Backend
"""
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import os
from config.settings import (
    BACKEND_HOST, BACKEND_PORT, DEBUG, 
    GEMINI_API_KEY
)
from backend.routers import analyze_image, generate_first_aid, voice_input


# Lifespan context manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events"""
    # Startup
    print("🏥 AI First Aid Assistant Backend Starting...")
    print(f"Debug Mode: {DEBUG}")
    
    # Verify API key is configured
    if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
        print("⚠️ Warning: GEMINI_API_KEY not properly configured")
    else:
        print("✓ Gemini API configured")
    
    yield
    
    # Shutdown
    print("🏥 AI First Aid Assistant Backend Shutting Down...")


# Initialize FastAPI app
app = FastAPI(
    title="AI First Aid Assistant API",
    description="Medical image analysis and first aid guidance",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(analyze_image.router)
app.include_router(generate_first_aid.router)
app.include_router(voice_input.router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to AI First Aid Assistant API",
        "version": "1.0.0",
        "endpoints": {
            "analyze_image": "/analyze/image",
            "generate_first_aid": "/first-aid/generate",
            "voice_input": "/voice-input/transcribe",
            "emergency_guidance": "/first-aid/emergency/{injury_type}",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": "1.0.0"
    }


@app.get("/config")
async def get_config():
    """Get non-sensitive configuration"""
    return {
        "debug": DEBUG,
        "backend_host": BACKEND_HOST,
        "backend_port": BACKEND_PORT
    }


if __name__ == "__main__":
    import uvicorn
    
    print(f"""
    
    🏥 AI FIRST AID ASSISTANT BACKEND 🏥
    
    Starting server at http://{BACKEND_HOST}:{BACKEND_PORT}
    API Documentation: http://{BACKEND_HOST}:{BACKEND_PORT}/docs
    
    """)
    
    uvicorn.run(
        "backend.main:app",
        host=BACKEND_HOST,
        port=BACKEND_PORT,
        reload=DEBUG
    )

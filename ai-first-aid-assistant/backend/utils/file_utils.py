"""
File utility functions for the backend
"""
import os
import shutil
from pathlib import Path
import hashlib
from typing import Optional


def get_project_root() -> Path:
    """Get the root directory of the project"""
    return Path(__file__).parent.parent.parent


def ensure_directory_exists(directory_path: str) -> Path:
    """Ensure a directory exists, create it if it doesn't"""
    path = Path(directory_path)
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_file_hash(file_path: str) -> str:
    """Calculate MD5 hash of a file"""
    hash_md5 = hashlib.md5()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()


def save_uploaded_file(file_content: bytes, filename: str, temp_dir: str = "temp") -> str:
    """Save uploaded file to temporary directory"""
    temp_path = ensure_directory_exists(temp_dir)
    file_path = temp_path / filename
    
    with open(file_path, "wb") as f:
        f.write(file_content)
    
    return str(file_path)


def cleanup_temp_files(temp_dir: str = "temp") -> None:
    """Clean up temporary files"""
    if os.path.exists(temp_dir):
        try:
            # Try to remove individual files first
            for filename in os.listdir(temp_dir):
                file_path = os.path.join(temp_dir, filename)
                try:
                    if os.path.isfile(file_path):
                        os.unlink(file_path)
                except Exception:
                    pass  # Skip files that are locked or can't be deleted
            
            # Then try to remove the directory
            try:
                os.rmdir(temp_dir)
            except Exception:
                pass  # Directory may still have files or be in use
        except Exception:
            pass  # Silently fail if cleanup has issues


def is_image_file(filename: str) -> bool:
    """Check if file is an image"""
    allowed_extensions = {"jpg", "jpeg", "png", "gif", "webp"}
    return filename.lower().split(".")[-1] in allowed_extensions

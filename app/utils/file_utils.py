import os
import shutil
import uuid
import aiofiles
from fastapi import UploadFile
from app.config.settings import get_settings

settings = get_settings()

async def save_upload_file(upload_file: UploadFile) -> str:
    """
    Saves the uploaded file to the configured upload directory.
    Returns the absolute path to the saved file.
    """
    MAX_SIZE = 10 * 1024 * 1024  # 10MB Limit
    
    file_id = str(uuid.uuid4())
    extension = os.path.splitext(upload_file.filename)[1]
    file_name = f"{file_id}{extension}"
    file_path = os.path.join(settings.UPLOAD_DIR, file_name)
    
    total_size = 0
    
    try:
        async with aiofiles.open(file_path, 'wb') as out_file:
            while content := await upload_file.read(1024 * 1024):  # Read 1MB chunks
                total_size += len(content)
                if total_size > MAX_SIZE:
                    raise Exception("File size exceeds 10MB limit.")
                await out_file.write(content)
    except Exception as e:
        # Cleanup partial file if error occurs
        if os.path.exists(file_path):
            os.remove(file_path)
        raise e
            
    return file_path

def delete_file(file_path: str):
    """
    Safely deletes a file from the filesystem.
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
    except Exception as e:
        # In a real app, use logger
        print(f"Error deleting file {file_path}: {e}")

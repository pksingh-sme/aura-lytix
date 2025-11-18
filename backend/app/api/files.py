from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas
from app.api import deps
from app.core.config import settings
from app.utils.minio_client import MinioClient
import uuid

router = APIRouter()

@router.post("/", response_model=schemas.File)
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Upload a file for processing.
    """
    # Generate a unique ID for the file
    file_id = str(uuid.uuid4())
    
    # Save file to MinIO
    minio_client = MinioClient()
    file_url = minio_client.upload_file(file_id, file.file, file.content_type)
    
    # Create file record in database
    file_in = schemas.FileCreate(
        id=file_id,
        filename=file.filename,
        content_type=file.content_type,
        size=file.size,
        file_type=get_file_type(file.content_type)
    )
    
    db_file = crud.file.create(db, obj_in=file_in, user_id=current_user.id)
    
    # Queue processing job
    job_in = schemas.JobCreate(
        file_id=file_id,
        user_id=current_user.id,
        job_type=get_processing_job_type(file.content_type)
    )
    crud.job.create(db, obj_in=job_in)
    
    return db_file

@router.get("/", response_model=List[schemas.File])
def get_files(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Retrieve files for the current user.
    """
    files = crud.file.get_multi_by_user(db, user_id=current_user.id, skip=skip, limit=limit)
    return files

@router.get("/{file_id}", response_model=schemas.File)
def get_file(
    file_id: str,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Get file by ID.
    """
    file = crud.file.get(db, id=file_id)
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    if file.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return file

@router.delete("/{file_id}", response_model=schemas.File)
def delete_file(
    file_id: str,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Delete a file.
    """
    file = crud.file.get(db, id=file_id)
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    if file.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    # Delete from MinIO
    minio_client = MinioClient()
    minio_client.delete_file(file_id)
    
    # Delete from database
    file = crud.file.remove(db, id=file_id)
    return file

def get_file_type(content_type: str) -> str:
    """
    Determine file type from content type.
    """
    if content_type.startswith("image/"):
        return "image"
    elif content_type.startswith("video/"):
        return "video"
    elif content_type.startswith("audio/"):
        return "audio"
    elif content_type in ["application/pdf", "text/plain"]:
        return "document"
    else:
        return "other"

def get_processing_job_type(content_type: str) -> str:
    """
    Determine processing job type from content type.
    """
    if content_type.startswith("image/"):
        return "ocr"
    elif content_type.startswith("video/"):
        return "object_detection"
    elif content_type.startswith("audio/"):
        return "transcription"
    elif content_type == "application/pdf":
        return "ocr"
    else:
        return "other"
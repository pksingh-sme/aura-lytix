from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any
from app.models.file import FileType, ProcessingStatus

class FileBase(BaseModel):
    filename: str
    content_type: str
    size: int
    file_type: FileType

class FileCreate(FileBase):
    pass

class FileUpdate(BaseModel):
    status: Optional[ProcessingStatus] = None
    metadata_json: Optional[Dict[str, Any]] = None

class FileInDBBase(FileBase):
    id: str
    status: ProcessingStatus
    user_id: int
    metadata_json: Optional[Dict[str, Any]] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    processed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class File(FileInDBBase):
    pass

class FileInDB(FileInDBBase):
    pass
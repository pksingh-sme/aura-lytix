from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class TranscriptBase(BaseModel):
    file_id: str
    content: str
    language: Optional[str] = None
    confidence: Optional[int] = None

class TranscriptCreate(TranscriptBase):
    pass

class TranscriptUpdate(BaseModel):
    content: Optional[str] = None
    language: Optional[str] = None
    confidence: Optional[int] = None

class TranscriptInDBBase(TranscriptBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class Transcript(TranscriptInDBBase):
    pass

class TranscriptInDB(TranscriptInDBBase):
    pass
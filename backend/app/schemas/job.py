from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any
from app.models.job import JobType, JobStatus

class JobBase(BaseModel):
    file_id: str
    job_type: JobType

class JobCreate(JobBase):
    user_id: int

class JobUpdate(BaseModel):
    status: Optional[JobStatus] = None
    result: Optional[Dict[str, Any]] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

class JobInDBBase(JobBase):
    id: str
    user_id: int
    status: JobStatus
    result: Optional[Dict[str, Any]] = None
    created_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class Job(JobInDBBase):
    pass

class JobInDB(JobInDBBase):
    pass
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class EmbeddingBase(BaseModel):
    file_id: str
    content: str
    embedding: str  # JSON array of floats
    similarity_score: Optional[float] = None

class EmbeddingCreate(EmbeddingBase):
    pass

class EmbeddingUpdate(BaseModel):
    similarity_score: Optional[float] = None

class EmbeddingInDBBase(EmbeddingBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class Embedding(EmbeddingInDBBase):
    pass

class EmbeddingInDB(EmbeddingInDBBase):
    pass
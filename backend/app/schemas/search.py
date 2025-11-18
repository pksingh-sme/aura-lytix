from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import date

class SearchFilters(BaseModel):
    file_types: Optional[List[str]] = None
    date_range: Optional[Dict[str, date]] = None

class SearchRequest(BaseModel):
    query: str
    limit: Optional[int] = 10
    filters: Optional[SearchFilters] = None

class SearchResult(BaseModel):
    id: str
    file_id: str
    content: str
    score: float
    metadata: Optional[Dict[str, Any]] = None

class SearchResponse(BaseModel):
    results: List[SearchResult]
    total: int
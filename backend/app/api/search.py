from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import schemas
from app.api import deps
from app.services.search_service import SearchService

router = APIRouter()

@router.post("/", response_model=schemas.SearchResponse)
def search(
    search_request: schemas.SearchRequest,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Perform semantic search across processed content.
    """
    search_service = SearchService(db)
    results = search_service.search(
        query=search_request.query,
        user_id=current_user.id,
        limit=search_request.limit,
        filters=search_request.filters
    )
    return results
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import schemas, crud
from app.api import deps
from app.services.metrics_service import MetricsService
from app.services.notification_service import NotificationService

router = APIRouter()

@router.get("/metrics")
def get_metrics(
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Get system metrics for dashboard.
    """
    # Check if user is admin (simplified implementation)
    if not is_admin(current_user):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    metrics_service = MetricsService(db)
    return metrics_service.get_system_metrics()

@router.get("/users", response_model=List[schemas.User])
def get_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Get all users (admin only).
    """
    # Check if user is admin (simplified implementation)
    if not is_admin(current_user):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    users = crud.user.get_multi(db, skip=skip, limit=limit)
    return users

@router.post("/notifications")
def send_notification(
    notification_request: schemas.NotificationCreate,
    db: Session = Depends(deps.get_db),
    current_user: schemas.User = Depends(deps.get_current_active_user)
):
    """
    Send system notification.
    """
    # Check if user is admin (simplified implementation)
    if not is_admin(current_user):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    notification_service = NotificationService(db)
    result = notification_service.send_notification(
        title=notification_request.title,
        message=notification_request.message,
        notification_type=notification_request.notification_type
    )
    return result

def is_admin(user: schemas.User) -> bool:
    """
    Check if user is admin (simplified implementation).
    In a real implementation, this would check user roles/permissions.
    """
    # For now, we'll assume user with ID 1 is admin
    return user.id == 1
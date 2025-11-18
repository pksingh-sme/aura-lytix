from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.models.notification import NotificationType, NotificationStatus

class NotificationBase(BaseModel):
    title: str
    message: str
    notification_type: NotificationType

class NotificationCreate(NotificationBase):
    user_id: int

class NotificationUpdate(BaseModel):
    status: Optional[NotificationStatus] = None
    is_read: Optional[bool] = None
    sent_at: Optional[datetime] = None

class NotificationInDBBase(NotificationBase):
    id: str
    user_id: int
    status: NotificationStatus
    is_read: bool
    created_at: datetime
    sent_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class Notification(NotificationInDBBase):
    pass

class NotificationInDB(NotificationInDBBase):
    pass
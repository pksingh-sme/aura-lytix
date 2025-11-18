from sqlalchemy.orm import Session
from app.models.notification import Notification
from app.schemas.notification import NotificationCreate

def get(db: Session, id: str):
    return db.query(Notification).filter(Notification.id == id).first()

def get_multi_by_user(db: Session, *, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(Notification).filter(Notification.user_id == user_id).offset(skip).limit(limit).all()

def create(db: Session, *, obj_in: NotificationCreate):
    db_obj = Notification(
        user_id=obj_in.user_id,
        title=obj_in.title,
        message=obj_in.message,
        notification_type=obj_in.notification_type
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def mark_as_read(db: Session, *, db_obj: Notification):
    db_obj.is_read = True
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
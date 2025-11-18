from sqlalchemy.orm import Session
from app.models.file import File
from app.schemas.file import FileCreate, FileUpdate

def get(db: Session, id: str):
    return db.query(File).filter(File.id == id).first()

def get_multi_by_user(db: Session, *, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(File).filter(File.user_id == user_id).offset(skip).limit(limit).all()

def create(db: Session, *, obj_in: FileCreate, user_id: int):
    db_obj = File(
        filename=obj_in.filename,
        content_type=obj_in.content_type,
        size=obj_in.size,
        file_type=obj_in.file_type,
        user_id=user_id
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, *, db_obj: File, obj_in: FileUpdate):
    update_data = obj_in.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_obj, field, value)
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def remove(db: Session, *, id: str):
    obj = db.query(File).filter(File.id == id).first()
    db.delete(obj)
    db.commit()
    return obj
from sqlalchemy.orm import Session
from app.models.job import Job
from app.schemas.job import JobCreate

def get(db: Session, id: str):
    return db.query(Job).filter(Job.id == id).first()

def get_multi_by_user(db: Session, *, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(Job).filter(Job.user_id == user_id).offset(skip).limit(limit).all()

def get_multi_by_file(db: Session, *, file_id: str, skip: int = 0, limit: int = 100):
    return db.query(Job).filter(Job.file_id == file_id).offset(skip).limit(limit).all()

def create(db: Session, *, obj_in: JobCreate):
    db_obj = Job(
        file_id=obj_in.file_id,
        user_id=obj_in.user_id,
        job_type=obj_in.job_type
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update_status(db: Session, *, db_obj: Job, status: str, result: dict | None = None):
    db_obj.status = status
    if result:
        db_obj.result = result
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
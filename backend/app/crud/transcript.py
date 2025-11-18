from sqlalchemy.orm import Session
from app.models.transcript import Transcript
from app.schemas.transcript import TranscriptCreate

def get(db: Session, id: str):
    return db.query(Transcript).filter(Transcript.id == id).first()

def get_by_file(db: Session, file_id: str):
    return db.query(Transcript).filter(Transcript.file_id == file_id).all()

def create(db: Session, *, obj_in: TranscriptCreate):
    db_obj = Transcript(
        file_id=obj_in.file_id,
        content=obj_in.content,
        language=obj_in.language,
        confidence=obj_in.confidence
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
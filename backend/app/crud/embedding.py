from sqlalchemy.orm import Session
from app.models.embedding import Embedding
from app.schemas.embedding import EmbeddingCreate

def get(db: Session, id: str):
    return db.query(Embedding).filter(Embedding.id == id).first()

def get_by_file(db: Session, file_id: str):
    return db.query(Embedding).filter(Embedding.file_id == file_id).all()

def create(db: Session, *, obj_in: EmbeddingCreate):
    db_obj = Embedding(
        file_id=obj_in.file_id,
        content=obj_in.content,
        embedding=obj_in.embedding,
        similarity_score=obj_in.similarity_score
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
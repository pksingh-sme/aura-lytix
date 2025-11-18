from typing import Any
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import Session

Base = declarative_base()

class BaseMixin:
    def save(self, db: Session) -> None:
        db.add(self)
        db.commit()
        db.refresh(self)
        
    def delete(self, db: Session) -> None:
        db.delete(self)
        db.commit()
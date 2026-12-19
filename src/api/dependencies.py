from fastapi import Depends
from sqlalchemy.orm import Session

from src.database.session import get_db
from src.services.notes import NotesService


def get_notes_service(db: Session = Depends(get_db)) -> NotesService:
    return NotesService(db)

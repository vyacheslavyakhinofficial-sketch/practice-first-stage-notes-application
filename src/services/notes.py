from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.repositories.notes import NotesRepository
from src.schemas.notes import NoteCreate, NoteUpdate, NoteResponse

class NotesService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = NotesRepository(db)

    def get_all(self,) -> list[NoteResponse]:
        stmt = self.repo.get_all()
        return [NoteResponse.model_validate(note) for note in stmt]

    def get_by_id(self, note_id: int):
        stmt = self.repo.get_by_id(note_id)
        if stmt is None:
            raise HTTPException(status_code=404, detail="Note is not found")
        return NoteResponse.model_validate(stmt)

    def create(self, payload: NoteCreate) -> NoteResponse:
        stmt = self.repo.create(title=payload.title, content=payload.content)
        self.db.commit()
        return NoteResponse.model_validate(stmt)

    def update(self, note_id: int,
               payload: NoteUpdate) -> NoteResponse:
        stmt = self.repo.get_by_id(note_id)
        if payload.title is not None:
            stmt.title = payload.title
        if payload.content is not None:
            stmt.content = payload.content
        self.db.commit()
        return NoteResponse.model_validate(stmt)

    def update_all(self, title: str | None = None,
                    content: str | None = None) -> int:
        if title is None and content is None:
            raise HTTPException(status_code=422, detail="Nothing to update")
        stmt = self.repo.update_all(title, content)
        self.db.commit()
        return stmt

    def delete_by_id(self, note_id: int):
        stmt = self.repo.delete_by_id(note_id)
        self.db.commit()
        return stmt

    def delete_all(self) -> int:
        stmt = self.repo.delete_all()
        self.db.commit()
        return stmt

class NotFoundError(Exception):
        pass
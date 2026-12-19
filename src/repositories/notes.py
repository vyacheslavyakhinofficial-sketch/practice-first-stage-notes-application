from collections.abc import Sequence

from fastapi import HTTPException
from sqlalchemy import delete, select, update
from sqlalchemy.orm import Session

from src.models.base import NotesORM


class NotesRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> Sequence[NotesORM]:
        return self.db.scalars(select(NotesORM)).all()

    def get_by_id(self, note_id: int) -> NotesORM:
        stmt = self.db.get(NotesORM, note_id)
        if stmt is None:
            raise HTTPException(status_code=404, detail="Note is not found")
        return stmt

    def create(self, title: str, content: str) -> NotesORM:
        stmt = NotesORM(title=title, content=content)
        self.db.add(stmt)
        self.db.flush()
        return stmt

    def update(self, note_id: int, title: str, content: str) -> NotesORM:
        stmt = self.db.get(NotesORM, note_id)
        if stmt is None:
            raise HTTPException(status_code=404, detail="Note is not found")
        stmt.title = title
        stmt.content = content
        self.db.flush()
        return stmt

    def update_all(self, title: str | None = None, content: str | None = None) -> None:
        values: dict = {}
        if title is not None:
            values["title"] = title
        if content is not None:
            values["content"] = content
        if not values:
            return
        stmt = update(NotesORM).values(**values)
        self.db.execute(stmt)

    def delete_by_id(self, note_id) -> None:
        stmt = self.db.get(NotesORM, note_id)
        if stmt is None:
            raise HTTPException(status_code=404, detail="Note is not found")
        self.db.delete(stmt)

    def delete_all(self) -> None:
        self.db.execute(delete(NotesORM))

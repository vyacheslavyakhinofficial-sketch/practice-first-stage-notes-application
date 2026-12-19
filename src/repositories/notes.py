from sqlalchemy import select, update, delete
from sqlalchemy.orm import Session
from src.models.base import NotesORM
from fastapi import HTTPException

class NotesRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> list[NotesORM]:
        return self.db.scalars(select(NotesORM)).all()

    def get_by_id(self, note_id: int) -> NotesORM:
        return self.db.get(NotesORM, note_id)

    def create(self, title: str, content: str) -> NotesORM:
        stmt = NotesORM(title=title, content=content)
        self.db.add(stmt)
        self.db.flush()
        return stmt

    def update(self, note_id: int, title: str, content: str) -> NotesORM:
        stmt = self.db.get(NotesORM, note_id)
        if stmt is None:
            raise HTTPException(status=404, detail="Note is not found")
        stmt.title = title
        stmt.content = content
        self.db.flush()
        return stmt

    def update_all(self, title: str | None= None,
                    content: str | None= None) -> int:
        values: dict = {}
        if title is not None:
            values["title"] = title
        if content is not None:
            values["content"] = content
        if not values:
            return 0
        stmt = update(NotesORM).values(**values)
        result = self.db.execute(stmt)
        return result.rowcount

    def delete_by_id(self, note_id) -> None:
        stmt = self.db.get(NotesORM, note_id)
        if stmt is None:
            raise HTTPException(status_code=404, detail="Note is not found")
        self.db.delete(stmt)
        self.db.flush()
        return None

    def delete_all(self) -> int:
        stmt = delete(NotesORM)
        result = self.db.execute(stmt)
        self.db.flush()
        return result.rowcount
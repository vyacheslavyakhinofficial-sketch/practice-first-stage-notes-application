from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class NotesORM(Base):
    __tablename__ = "Notes"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(116), nullable=False)
    content: Mapped[str] = mapped_column(String(266), nullable=False)

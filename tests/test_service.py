from unittest.mock import Mock

from src.models.base import NotesORM
from src.schemas.notes import NoteResponse
from src.services.notes import NotesService


def test_get_all(
    service: NotesService,
    repository_mock: Mock,
) -> None:
    repository_mock.get_all.return_value = [
        NotesORM(id="1", title="pytest", content="Изучить pytest"),
        NotesORM(id="2", title="task", content="Написать первый тест"),
    ]
    result = service.get_all()

    assert result == [
        NoteResponse(id="1", title="pytest", content="Изучить pytest"),
        NoteResponse(id="2", title="task", content="Написать первый тест"),
    ]

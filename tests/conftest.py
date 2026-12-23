from unittest.mock import Mock

import pytest
from sqlalchemy.orm import Session

from src.repositories.notes import NotesRepository
from src.services.notes import NotesService


@pytest.fixture
def db_mock() -> Mock:
    return Mock(spec=Session)


@pytest.fixture
def repository_mock() -> Mock:
    return Mock(spec=NotesRepository)


@pytest.fixture
def service(db_mock: Mock, repository_mock: Mock) -> NotesService:
    notes_service = NotesService(db_mock)
    notes_service.repo = repository_mock
    return notes_service

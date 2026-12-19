from fastapi import APIRouter, Depends, HTTPException, status
from src.api.dependencies import get_notes_service
from src.schemas.notes import NoteCreate, NoteUpdate, NoteResponse
from src.services.notes import NotesService, NotFoundError

router = APIRouter(prefix="/notes", tags=["Notes"])

@router.get("", response_model=list[NoteResponse])
def get_all(service: NotesService = Depends(get_notes_service)) -> list[NoteResponse]:
    return service.get_all()

@router.get("{/note_id}", response_model=NoteResponse)
def get_by_id(note_id: int, service: NotesService = Depends(get_notes_service)):
    return service.get_by_id(note_id)

@router.post("", response_model=NoteResponse)
def create(payload: NoteCreate, service: NotesService = Depends(get_notes_service)):
    return service.create(payload)

@router.patch("{/note_id}", response_model=NoteResponse)
def update(note_id: int, payload: NoteUpdate, service: NotesService = Depends(get_notes_service)):
    return service.update(note_id, payload)

@router.put("", response_model=dict)
def update_all(title: str | None = None,
               content: str | None = None,
               service: NotesService = Depends(get_notes_service)) -> dict:
    count = service.update_all(title, content)
    return {"updated": count}

@router.delete("{/note_id}", response_model=None)
def delete_by_id(note_id, service: NotesService = Depends(get_notes_service)):
    return service.delete_by_id(note_id)

@router.delete("", response_model=dict)
def delete_all(service: NotesService = Depends(get_notes_service)) -> dict:
    count = service.delete_all()
    return {"deleted": count}

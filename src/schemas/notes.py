from pydantic import BaseModel, ConfigDict, Field
from typing import Optional

class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=116)
    content: str = Field(min_length=1, max_length=266)

class NoteUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=116)
    content: Optional[str] = Field(default=None, min_length=1, max_length=266)

class NoteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    content: str
    
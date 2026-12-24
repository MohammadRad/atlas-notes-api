from pydantic import BaseModel, Field
from typing import List, Optional

class NoteBase(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str = ""

class NoteCreate(NoteBase):
    tags: List[str] = []

class NoteUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    content: Optional[str] = None
    tags: Optional[List[str]] = None

class NoteRead(NoteBase):
    id: int
    tags: List[str]
    class Config:
        from_attributes = True

class NoteList(BaseModel):
    total: int
    items: List[NoteRead]

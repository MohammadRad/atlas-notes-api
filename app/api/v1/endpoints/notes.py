from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.db.session import get_db, Base, engine
from app.schemas.note import NoteCreate, NoteRead, NoteList, NoteUpdate
from app.api.v1.endpoints.users import current_user
from app.models.note import Note
from app.services.notes import ensure_tags, list_notes

router = APIRouter()
Base.metadata.create_all(bind=engine)  # demo only

@router.post("", response_model=NoteRead, status_code=201)
def create_note(payload: NoteCreate, db: Session = Depends(get_db), user=Depends(current_user)):
    note = Note(owner_id=user.id, title=payload.title, content=payload.content)
    note.tags = ensure_tags(db, payload.tags)
    db.add(note); db.commit(); db.refresh(note)
    return NoteRead(id=note.id, title=note.title, content=note.content, tags=[t.name for t in note.tags])

@router.get("", response_model=NoteList)
def list_my_notes(
    search: Optional[str] = None,
    tag: Optional[str] = None,
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    user=Depends(current_user),
):
    total, items = list_notes(db, owner_id=user.id, search=search, tag=tag, limit=limit, offset=offset)
    return NoteList(
        total=total,
        items=[NoteRead.model_validate(i, from_attributes=True) for i in items],
    )

@router.get("/{note_id}", response_model=NoteRead)
def get_note(note_id: int, db: Session = Depends(get_db), user=Depends(current_user)):
    note = db.get(Note, note_id)
    if not note or note.owner_id != user.id or note.is_deleted:
        raise HTTPException(status_code=404, detail="Note not found")
    return NoteRead.model_validate(note, from_attributes=True)

@router.patch("/{note_id}", response_model=NoteRead)
def update_note(note_id: int, payload: NoteUpdate, db: Session = Depends(get_db), user=Depends(current_user)):
    note = db.get(Note, note_id)
    if not note or note.owner_id != user.id or note.is_deleted:
        raise HTTPException(status_code=404, detail="Note not found")
    if payload.title is not None:
        note.title = payload.title
    if payload.content is not None:
        note.content = payload.content
    if payload.tags is not None:
        note.tags = ensure_tags(db, payload.tags)
    db.add(note); db.commit(); db.refresh(note)
    return NoteRead.model_validate(note, from_attributes=True)

@router.delete("/{note_id}", status_code=204)
def delete_note(note_id: int, db: Session = Depends(get_db), user=Depends(current_user)):
    note = db.get(Note, note_id)
    if not note or note.owner_id != user.id or note.is_deleted:
        return  # idempotent
    note.is_deleted = True
    db.add(note); db.commit()

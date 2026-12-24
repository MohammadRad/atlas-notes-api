from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from app.models.note import Note, Tag

def ensure_tags(db: Session, names: List[str]) -> List[Tag]:
    tags: List[Tag] = []
    for name in {n.strip().lower() for n in names if n.strip()}:
        tag = db.execute(select(Tag).where(Tag.name == name)).scalar_one_or_none()
        if not tag:
            tag = Tag(name=name)
            db.add(tag)
        tags.append(tag)
    return tags

def list_notes(db: Session, owner_id: int, search: Optional[str], tag: Optional[str], limit: int, offset: int) -> Tuple[int, List[Note]]:
    stmt = select(Note).where(Note.owner_id == owner_id, Note.is_deleted == False)  # noqa: E712
    if search:
        like = f"%{search.lower()}%"
        stmt = stmt.where(func.lower(Note.title).like(like) | func.lower(Note.content).like(like))
    if tag:
        stmt = stmt.join(Note.tags).where(func.lower(Tag.name) == tag.lower())
    total = db.execute(select(func.count()).select_from(stmt.subquery())).scalar_one()
    items = db.execute(stmt.order_by(Note.id.desc()).limit(limit).offset(offset)).scalars().all()
    return total, items

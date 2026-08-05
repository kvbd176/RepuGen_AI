from sqlalchemy.orm import Session
from app.models.note import Note
from app.models.user import User
from app.schemas.note_schema import NoteCreate
from app.schemas.note_schema import NoteUpdate

class NoteService:
    def create(self,db: Session,user: User,data: NoteCreate):
        note = Note(
            user_id=user.id,
            paper_id=data.paper_id,
            page=data.page,
            selected_text=data.selected_text,
            start_offset=data.start_offset,
            end_offset=data.end_offset,
            note=data.note,
            color=data.color
        )
        db.add(note)
        db.commit()
        db.refresh(note)
        return note

    def get_paper_notes(self,db: Session,paper_id: int):
        return (db.query(Note).filter(Note.paper_id == paper_id).order_by(Note.page, Note.created_at).all())
    
    def update(self,db: Session,note_id: int,data: NoteUpdate):
        note = (db.query(Note).filter(Note.id == note_id).first())
        if not note:
            return None
        note.note = data.note
        note.color = data.color
        db.commit()
        db.refresh(note)
        return note

    def delete(self,db: Session,note_id: int):
        note = (db.query(Note).filter(Note.id == note_id).first())
        if not note:
            return False
        db.delete(note)
        db.commit()
        return True
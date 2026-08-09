from sqlalchemy.orm import Session

from app.models.note import Note
from app.models.user import User
from app.schemas.note_schema import NoteCreate, NoteUpdate


class NoteService:

    def create(
        self,
        db: Session,
        user: User,
        data: NoteCreate
    ):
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

    def get_paper_notes(
        self,
        db: Session,
        user_id: int,
        paper_id: int
    ):
        return (
            db.query(Note)
            .filter(
                Note.user_id == user_id,
                Note.paper_id == paper_id
            )
            .order_by(
                Note.page.asc(),
                Note.created_at.asc()
            )
            .all()
        )

    def update(
        self,
        db: Session,
        user_id: int,
        note_id: int,
        data: NoteUpdate
    ):
        note = (
            db.query(Note)
            .filter(
                Note.id == note_id,
                Note.user_id == user_id
            )
            .first()
        )

        if not note:
            return None

        note.note = data.note
        note.color = data.color

        db.commit()
        db.refresh(note)

        return note

    def delete(
        self,
        db: Session,
        user_id: int,
        note_id: int
    ):
        note = (
            db.query(Note)
            .filter(
                Note.id == note_id,
                Note.user_id == user_id
            )
            .first()
        )

        if not note:
            return False

        db.delete(note)
        db.commit()

        return True
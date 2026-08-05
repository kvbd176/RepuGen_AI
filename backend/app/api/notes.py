from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.config.security import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.note_schema import NoteCreate
from app.schemas.note_schema import NoteUpdate
from app.services.note_service import NoteService


router = APIRouter(prefix="/notes",tags=["Notes"])
service = NoteService()

@router.post("/")
def create_note(
    data: NoteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.create(
        db=db,
        user=current_user,
        data=data
    )

@router.get("/{paper_id}")
def get_notes(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.get_paper_notes(
        db=db,
        paper_id=paper_id
    )

@router.put("/{note_id}")
def update_note(
    note_id: int,
    data: NoteUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.update(
        db=db,
        note_id=note_id,
        data=data
    )

@router.delete("/{note_id}")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.delete(
        db=db,
        note_id=note_id
    )
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.security import get_current_user
from app.database.database import get_db
from app.models.user import User

from app.schemas.note_schema import (
    NoteCreate,
    NoteUpdate,
    NoteResponse
)

from app.services.note_service import NoteService


router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)

service = NoteService()


@router.post(
    "/",
    response_model=NoteResponse
)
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


@router.get(
    "/{paper_id}",
    response_model=list[NoteResponse]
)
def get_notes(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.get_paper_notes(
        db=db,
        user_id=current_user.id,
        paper_id=paper_id
    )


@router.put(
    "/{note_id}",
    response_model=NoteResponse
)
def update_note(
    note_id: int,
    data: NoteUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    note = service.update(
        db=db,
        user_id=current_user.id,
        note_id=note_id,
        data=data
    )

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


@router.delete("/{note_id}")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted = service.delete(
        db=db,
        user_id=current_user.id,
        note_id=note_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return {
        "message": "Note deleted successfully."
    }
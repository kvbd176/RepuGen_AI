from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.config.security import get_current_user
from app.database.database import get_db

from app.models.user import User

from app.schemas.highlight_schema import (
    HighlightCreate,
    HighlightUpdate,
    HighlightResponse
)

from app.services.highlight_service import HighlightService


router = APIRouter(
    prefix="/highlights",
    tags=["Highlights"]
)

service = HighlightService()


@router.post(
    "/",
    response_model=HighlightResponse
)
def create_highlight(
    data: HighlightCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.create(
        db=db,
        user_id=current_user.id,
        data=data
    )


@router.get(
    "/{paper_id}",
    response_model=list[HighlightResponse]
)
def get_highlights(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.get_paper_highlights(
        db=db,
        user_id=current_user.id,
        paper_id=paper_id
    )


@router.put(
    "/{highlight_id}",
    response_model=HighlightResponse
)
def update_highlight(
    highlight_id: int,
    data: HighlightUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    highlight = service.update(
        db=db,
        user_id=current_user.id,
        highlight_id=highlight_id,
        color=data.color
    )

    if not highlight:
        raise HTTPException(
            status_code=404,
            detail="Highlight not found"
        )

    return highlight


@router.delete("/{highlight_id}")
def delete_highlight(
    highlight_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted = service.delete(
        db=db,
        user_id=current_user.id,
        highlight_id=highlight_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Highlight not found"
        )

    return {
        "message": "Highlight deleted successfully."
    }
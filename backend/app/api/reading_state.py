from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.config.security import get_current_user
from app.models.user import User
from app.schemas.reading_state_schema import (
    ReadingStateUpdate,
    ReadingStateResponse
)
from app.services.reading_state_service import ReadingStateService


router = APIRouter(
    prefix="/reading-state",
    tags=["Reading State"]
)


service = ReadingStateService()


@router.post(
    "/open/{paper_id}",
    response_model=ReadingStateResponse
)
def open_workspace(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.open_workspace(
        db=db,
        user_id=current_user.id,
        paper_id=paper_id
    )


@router.put(
    "/{paper_id}",
    response_model=ReadingStateResponse
)
def update(
    paper_id: int,
    data: ReadingStateUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.update(
        db=db,
        user_id=current_user.id,
        paper_id=paper_id,
        current_page=data.current_page,
        scroll_position=data.scroll_position,
        zoom_level=data.zoom_level
    )


@router.get(
    "/recent",
    response_model=list[ReadingStateResponse]
)
def recent(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.get_last_opened(
        db=db,
        user_id=current_user.id
    )
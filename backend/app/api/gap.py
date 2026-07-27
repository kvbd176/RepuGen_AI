from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.config.security import get_current_user

from app.models.user import User

from app.services.gap_service import GapService


router = APIRouter(
    prefix="/gap",
    tags=["Research Gap"]
)

service = GapService()


@router.post("/generate/{paper_id}")
def generate_gap(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return service.generate(
        db=db,
        user=current_user,
        paper_id=paper_id
    )
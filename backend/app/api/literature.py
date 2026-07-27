from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.security import get_current_user
from app.database.database import get_db
from app.models.user import User

from app.services.literature_service import LiteratureService

router = APIRouter(
    prefix="/literature",
    tags=["Literature Review"]
)

service = LiteratureService()


@router.post("/generate/{paper_id}")
def generate(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return service.generate(
        db=db,
        user=current_user,
        paper_id=paper_id
    )
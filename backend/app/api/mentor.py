from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.security import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.mentor_schema import MentorResponse
from app.services.mentor_service import MentorService

router = APIRouter(
    prefix="/mentor",
    tags=["Research Mentor"]
)

service = MentorService()


@router.post(
    "/generate/{paper_id}",
    response_model=MentorResponse
)
def generate(
    paper_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return service.generate(
        db=db,
        user_id=current_user.id,
        paper_id=paper_id
    )
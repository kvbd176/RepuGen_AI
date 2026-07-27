from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.security import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.citation_schema import CitationResponse
from app.services.citation_service import CitationService

router = APIRouter(
    prefix="/citation",
    tags=["Citation Trust Score"]
)

service = CitationService()


@router.post(
    "/generate/{paper_id}",
    response_model=CitationResponse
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
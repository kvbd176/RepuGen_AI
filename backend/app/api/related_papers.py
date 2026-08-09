from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.config.security import get_current_user
from app.models.user import User
from app.schemas.related_paper_schema import RelatedPaperResponse
from app.services.related_paper_service import RelatedPaperService


router = APIRouter(
    prefix="/related-papers",
    tags=["Related Papers"]
)


service = RelatedPaperService()


@router.get(
    "/{paper_id}",
    response_model=list[RelatedPaperResponse]
)
def get_related_papers(
    paper_id: int,
    limit: int = Query(
        default=5,
        ge=1,
        le=20
    ),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return service.get_related_papers(
        db=db,
        user_id=current_user.id,
        paper_id=paper_id,
        top_k=limit
    )
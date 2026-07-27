from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.config.security import get_current_user

from app.models.user import User

from app.services.compare_service import CompareService

router = APIRouter(
    prefix="/compare",
    tags=["Paper Comparison"]
)

service = CompareService()


@router.post("/{paper1_id}/{paper2_id}")
def compare_papers(
    paper1_id: int,
    paper2_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return service.compare(
        db=db,
        user=current_user,
        paper1_id=paper1_id,
        paper2_id=paper2_id
    )
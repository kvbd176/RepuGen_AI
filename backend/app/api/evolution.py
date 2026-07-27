from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.security import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.evolution_schema import EvolutionResponse
from app.services.evolution_service import EvolutionService

router = APIRouter(
    prefix="/evolution",
    tags=["Research Evolution"]
)

service = EvolutionService()


@router.post(
    "/generate/{paper_id}",
    response_model=EvolutionResponse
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
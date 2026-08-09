from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.config.security import get_current_user

from app.models.user import User
from app.schemas.ai_response_schema import AIResponse

from app.services.literature_service import LiteratureService
from app.services.gap_service import GapService
from app.services.mentor_service import MentorService
from app.services.roadmap_service import RoadmapService
from app.services.debate_service import DebateService
from app.services.evolution_service import EvolutionService
from app.services.citation_service import CitationService
from app.services.summary_service import SummaryService


router = APIRouter(
    prefix="/research",
    tags=["Research AI"]
)


literature_service = LiteratureService()
gap_service = GapService()
mentor_service = MentorService()
roadmap_service = RoadmapService()
debate_service = DebateService()
evolution_service = EvolutionService()
citation_service = CitationService()


@router.post(
    "/literature/{paper_id}"
)
def generate_literature(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return literature_service.generate(
        db=db,
        user=current_user,
        paper_id=paper_id
    )


@router.post(
    "/gap/{paper_id}"
)
def generate_gap(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return gap_service.generate(
        db=db,
        user=current_user,
        paper_id=paper_id
    )


@router.post(
    "/mentor/{paper_id}",
    response_model=AIResponse
)
def generate_mentor(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return mentor_service.generate(
        db=db,
        user=current_user,
        paper_id=paper_id
    )


@router.post(
    "/roadmap/{paper_id}",
    response_model=AIResponse
)
def generate_roadmap(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return roadmap_service.generate(
        db=db,
        user=current_user,
        paper_id=paper_id
    )


@router.post(
    "/debate/{paper_id}",
    response_model=AIResponse
)
def generate_debate(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return debate_service.generate(
        db=db,
        user=current_user,
        paper_id=paper_id
    )


@router.post(
    "/evolution/{paper_id}",
    response_model=AIResponse
)
def generate_evolution(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return evolution_service.generate(
        db=db,
        user=current_user,
        paper_id=paper_id
    )


@router.post(
    "/citation/{paper_id}",
    response_model=AIResponse
)
def generate_citation(
    paper_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return citation_service.generate(
        db=db,
        user=current_user,
        paper_id=paper_id
    )


@router.post("/summary/{paper_id}")
def generate_summary(
    paper_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    service = SummaryService()

    return service.generate(
        db=db,
        user=user,
        paper_id=paper_id
    )
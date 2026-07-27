from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.retrieval_schema import RetrievalRequest
from app.services.retrieval_service import RetrievalService

router = APIRouter(
    prefix="/retrieval",
    tags=["Retrieval"]
)

service = RetrievalService()


@router.post("/search")
def search(
    request: RetrievalRequest,
    db: Session = Depends(get_db)
):

    results = service.search(
        db=db,
        paper_id=request.paper_id,
        query=request.query,
        top_k=request.top_k
    )

    return {
        "results": results
    }
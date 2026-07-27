from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.chunk import Chunk
from app.schemas.chunk_schema import ChunkResponse

router = APIRouter(
    prefix="/chunks",
    tags=["Chunks"]
)


@router.get("/{paper_id}", response_model=list[ChunkResponse])
def get_chunks(
    paper_id: int,
    db: Session = Depends(get_db)
):
    return (
        db.query(Chunk)
        .filter(Chunk.paper_id == paper_id)
        .all()
    )
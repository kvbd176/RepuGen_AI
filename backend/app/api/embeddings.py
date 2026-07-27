from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.chunk import Chunk
from app.services.embedding_service import generate_embeddings
from app.vector_db.faiss_store import FAISSStore

router = APIRouter(
    prefix="/embeddings",
    tags=["Embeddings"]
)


@router.post("/paper/{paper_id}")
def create_embeddings(
    paper_id: int,
    db: Session = Depends(get_db)
):

    store = FAISSStore()

    if not store.is_healthy():
        store.rebuild(db)

    chunks = (
        db.query(Chunk)
        .filter(
            Chunk.paper_id == paper_id,
            Chunk.embedding_created == False
        )
        .all()
    )

    if not chunks:
        return {
            "message": "No new chunks found."
        }

    texts = [chunk.text for chunk in chunks]

    vectors = generate_embeddings(texts)

    store = FAISSStore()

    for chunk, vector in zip(chunks, vectors):

        store.add_embedding(
            embedding=vector,
            chunk_id=chunk.id,
            paper_id=chunk.paper_id,
            page=chunk.page
        )

        chunk.embedding_created = True
        chunk.embedding_model = "all-MiniLM-L6-v2"

    store.save()

    db.commit()

    return {
        "embedded_chunks": len(chunks)
    }
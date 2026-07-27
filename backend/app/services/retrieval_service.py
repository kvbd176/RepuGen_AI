from sqlalchemy.orm import Session

from app.models.chunk import Chunk
from app.services.embedding_service import generate_embedding
from app.vector_db.faiss_store import FAISSStore


class RetrievalService:

    def __init__(self):
        pass

    def search(
        self,
        db: Session,
        paper_id: int,
        query: str,
        top_k: int = 5
    ):
        self.store = FAISSStore()

        query_vector = generate_embedding(query)

        matches = self.store.search(
            query_vector,
            k=min(50, self.store.index.ntotal)
        )

        results = []

        for match in matches:

            if match["paper_id"] != paper_id:
                continue

            chunk = (
                db.query(Chunk)
                .filter(Chunk.id == match["chunk_id"])
                .first()
            )

            if not chunk:
                continue

            score = round(match["score"], 4)

            if score >= 0.08:
                confidence = "High"
            elif score >= 0.05:
                confidence = "Medium"
            else:
                confidence = "Low"

            results.append(
                {
                    "chunk_id": chunk.id,
                    "page": chunk.page,
                    "score": score,
                    "confidence": confidence,
                    "text": chunk.text
                }
            )

        results = results[:top_k]

        return results
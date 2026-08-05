from sqlalchemy.orm import Session
from app.models.chunk import Chunk
from app.services.embedding_service import generate_embedding
from app.vector_db.faiss_store import FAISSStore

class RetrievalService:
    def __init__(self):
        self.store = FAISSStore()

    def search(self,db: Session,paper_id: int,query: str,top_k: int = 5):
        query_vector = generate_embedding(query)
        if self.store.index.ntotal == 0:
            return []
        matches = self.store.search(
            query_vector,
            k=min(top_k * 5,self.store.index.ntotal)
        )
        chunk_ids = [
            match["chunk_id"]
            for match in matches
            if match["paper_id"] == paper_id
        ]
        if not chunk_ids:
            return []
        chunks = (db.query(Chunk).filter(Chunk.id.in_(chunk_ids)).all())
        chunk_map = {
            chunk.id: chunk
            for chunk in chunks
        }
        results = []
        for match in matches:
            if match["paper_id"] != paper_id:
                continue
            chunk = chunk_map.get(match["chunk_id"])
            if not chunk:
                continue
            score = round(match["score"],4)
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
            if len(results) >= top_k:
                break
        return results
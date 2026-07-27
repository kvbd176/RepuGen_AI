from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.vector_db.faiss_store import FAISSStore

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

@router.post("/rebuild-faiss")
def rebuild(db: Session = Depends(get_db)):

    store = FAISSStore()

    store.rebuild(db)
    print("FAISS vectors:", self.index.ntotal)
    print("Metadata:", len(self.metadata))

    return {
        "message": "FAISS rebuilt successfully."
    }
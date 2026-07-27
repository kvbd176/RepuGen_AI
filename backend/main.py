from fastapi import FastAPI
from sqlalchemy.orm import Session
from app.database.database import SessionLocal
from app.vector_db.faiss_store import FAISSStore

from app.api.auth import router as auth_router
from app.api.papers import router as paper_router
from app.database.database import Base, engine
from app.api.chunks import router as chunk_router
from app.api.embeddings import router as embedding_router
from app.api.retrieval import router as retrieval_router
from app.api.chat import router as chat_router
from app.api.admin import router as admin_router
from app.api.reports import router as reports_router
from app.api.literature import router as literature_router
from app.api.gap import router as gap_router
from app.api.compare import router as compare_router
from app.api.mentor import router as mentor_router
from app.api.roadmap import router as roadmap_router
from app.api.debate import router as debate_router
from app.api.evolution import router as evolution_router
from app.api.citation import router as citation_router
from app.api.dashboard import router as dashboard_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="RepuGen AI",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(paper_router)
app.include_router(chunk_router)
app.include_router(embedding_router)
app.include_router(retrieval_router)
app.include_router(chat_router)
app.include_router(admin_router)
app.include_router(reports_router)
app.include_router(literature_router)
app.include_router(gap_router)
app.include_router(compare_router)
app.include_router(mentor_router)
app.include_router(roadmap_router)
app.include_router(debate_router)
app.include_router(evolution_router)
app.include_router(citation_router)
app.include_router(dashboard_router)

@app.on_event("startup")
def startup():
    db = SessionLocal()
    try:
        store = FAISSStore()
        if not store.is_healthy():
            store.rebuild(db)
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "RepuGen AI Backend Running"}
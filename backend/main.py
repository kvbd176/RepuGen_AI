from fastapi import FastAPI
from sqlalchemy.orm import Session
from app.database.database import SessionLocal
from app.vector_db.faiss_store import FAISSStore

from app.api.auth import router as auth_router
from app.api.papers import router as paper_router
from app.database.database import Base, engine
from app.api.chat import router as chat_router
from app.api.admin import router as admin_router
from app.api.reports import router as report_router
from app.api.compare import router as compare_router

from app.api.dashboard import router as dashboard_router
from app.api.workspace import router as workspace_router
from app.api.notes import router as notes_router
from app.api.reading_state import router as reading_state_router
from app.api.research import router as research_router
from app.api.highlight import router as highlight_router
from app.api.related_papers import router as related_papers_router

from app.models.user import User
from app.models.paper import Paper
from app.models.chunk import Chunk
from app.models.chat import Chat
from app.models.report import Report
from app.models.generated_output import GeneratedOutput
from app.models.note import Note
from app.models.highlight import Highlight
from app.models.paper_reading_state import PaperReadingState

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="RepuGen AI",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(paper_router)
app.include_router(chat_router)
app.include_router(admin_router)
app.include_router(report_router)
app.include_router(compare_router)

app.include_router(dashboard_router)
app.include_router(workspace_router)
app.include_router(notes_router)
app.include_router(reading_state_router)
app.include_router(research_router)
app.include_router(highlight_router)
app.include_router(related_papers_router)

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
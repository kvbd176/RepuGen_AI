from sqlalchemy.orm import Session
from app.models.paper import Paper
from app.models.chat import Chat
from app.models.chunk import Chunk
from app.models.generated_output import GeneratedOutput
from app.services.workspace_builder import WorkspaceBuilder
from app.models.paper_reading_state import PaperReadingState

class WorkspaceService:
    def get_workspace(self,db: Session,paper_id: int):
        paper = (db.query(Paper).filter(Paper.id == paper_id).first())
        if not paper:
            return {
                "message": "Paper not found."
            }
        outputs = (db.query(GeneratedOutput)
                .filter(GeneratedOutput.paper_id == paper_id)
                .order_by(GeneratedOutput.created_at.desc())
                .all())
        chats = (db.query(Chat).filter(Chat.paper_id == paper_id).order_by(Chat.created_at.desc()).limit(10).all())
        chunk_count = (db.query(Chunk).filter(Chunk.paper_id == paper_id).count())
        workspace = WorkspaceBuilder.build_outputs(outputs)
        generated_modules = len(set(
                output.module
                for output in outputs
            )
        )
        reading_state = (db.query(PaperReadingState).filter(
                PaperReadingState.paper_id == paper_id
            )
            .first()
        )
        return {
            "paper": {
                "id": paper.id,
                "title": paper.title,
                "filename": paper.filename,
                "pages": paper.total_pages,
                "status": paper.status,
                "uploaded_at": paper.created_at
            },
            "workspace": workspace,
            "recent_chats": [
                {
                    "id": chat.id,
                    "question": chat.question,
                    "answer": chat.answer,
                    "created_at": chat.created_at
                }
                for chat in chats
            ],
            "statistics": {
                "pages": paper.total_pages,
                "chunks": chunk_count,
                "generated_modules": generated_modules,
                "chat_count": len(chats),
                "status": paper.status
            },
            "reading_state": {
            "current_page": (
                reading_state.current_page
                if reading_state else 1
            ),
            "scroll_position": (
                reading_state.scroll_position
                if reading_state else 0
            ),
            "zoom_level": (
                reading_state.zoom_level
                if reading_state else 1
            )
            },
        }
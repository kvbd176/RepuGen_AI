from sqlalchemy.orm import Session

from app.models.paper import Paper
from app.models.chat import Chat
from app.models.chunk import Chunk
from app.models.generated_output import GeneratedOutput
from app.models.highlight import Highlight
from app.models.paper_reading_state import PaperReadingState

from app.services.workspace_builder import WorkspaceBuilder
from app.models.note import Note


class WorkspaceService:

    def get_workspace(
        self,
        db: Session,
        user_id: int,
        paper_id: int
    ):

        paper = (
            db.query(Paper)
            .filter(
                Paper.id == paper_id,
                Paper.user_id == user_id
            )
            .first()
        )

        if not paper:
            return {
                "message": "Paper not found."
            }

        # -----------------------------------
        # Generated AI outputs
        # -----------------------------------

        outputs = (
            db.query(GeneratedOutput)
            .filter(
                GeneratedOutput.paper_id == paper_id
            )
            .all()
        )

        workspace = WorkspaceBuilder.build_outputs(outputs)

        # -----------------------------------
        # Recent chats
        # -----------------------------------

        chats = (
            db.query(Chat)
            .filter(
                Chat.paper_id == paper_id
            )
            .order_by(
                Chat.created_at.desc()
            )
            .limit(10)
            .all()
        )

        # -----------------------------------
        # Chunk statistics
        # -----------------------------------

        chunk_count = (
            db.query(Chunk)
            .filter(
                Chunk.paper_id == paper_id
            )
            .count()
        )

        # -----------------------------------
        # Reading state
        # -----------------------------------

        reading_state = (
            db.query(PaperReadingState)
            .filter(
                PaperReadingState.user_id == user_id,
                PaperReadingState.paper_id == paper_id
            )
            .first()
        )

        # -----------------------------------
        # Highlights
        # -----------------------------------

        highlights = (
            db.query(Highlight)
            .filter(
                Highlight.user_id == user_id,
                Highlight.paper_id == paper_id
            )
            .order_by(
                Highlight.page.asc(),
                Highlight.start_offset.asc()
            )
            .all()
        )


        # -----------------------------------
        # Notes
        # -----------------------------------

        notes = (
            db.query(Note)
            .filter(
                Note.user_id == user_id,
                Note.paper_id == paper_id
            )
            .order_by(
                Note.page.asc(),
                Note.created_at.asc()
            )
            .all()
        )

        # -----------------------------------
        # Response
        # -----------------------------------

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

            "reading_state": (
                {
                    "id": reading_state.id,
                    "paper_id": reading_state.paper_id,
                    "current_page": reading_state.current_page,
                    "scroll_position": reading_state.scroll_position,
                    "zoom_level": reading_state.zoom_level,
                    "last_opened": reading_state.last_opened,
                    "updated_at": reading_state.updated_at
                }
                if reading_state
                else None
            ),

            "highlights": [
                {
                    "id": highlight.id,
                    "page": highlight.page,
                    "selected_text": highlight.selected_text,
                    "start_offset": highlight.start_offset,
                    "end_offset": highlight.end_offset,
                    "color": highlight.color,
                    "created_at": highlight.created_at
                }
                for highlight in highlights
            ],

            "recent_chats": [
                {
                    "id": chat.id,
                    "question": chat.question,
                    "answer": chat.answer,
                    "citations": chat.citations,
                    "created_at": chat.created_at
                }
                for chat in chats
            ],

            "statistics": {
                "pages": paper.total_pages,
                "chunks": chunk_count,
                "generated_modules": len(outputs),
                "chat_count": len(chats),
                "highlight_count": len(highlights),
                "note_count": len(notes),
                "status": paper.status
            }
        }
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.paper import Paper
from app.models.chat import Chat
from app.models.report import Report
from app.models.chunk import Chunk


class DashboardService:

    def get_dashboard(
        self,
        db: Session,
        user_id: int
    ):

        papers = (
            db.query(Paper)
            .filter(Paper.user_id == user_id)
            .count()
        )

        chats = (
            db.query(Chat)
            .filter(Chat.user_id == user_id)
            .count()
        )

        reports = (
            db.query(Report)
            .filter(Report.user_id == user_id)
            .count()
        )

        chunks = (
            db.query(Chunk)
            .join(Paper, Chunk.paper_id == Paper.id)
            .filter(Paper.user_id == user_id)
            .count()
        )

        recent_papers = (
            db.query(Paper)
            .filter(Paper.user_id == user_id)
            .order_by(Paper.created_at.desc())
            .limit(5)
            .all()
        )

        recent_reports = (
            db.query(Report)
            .filter(Report.user_id == user_id)
            .order_by(Report.created_at.desc())
            .limit(5)
            .all()
        )

        recent_chats = (
            db.query(Chat)
            .filter(Chat.user_id == user_id)
            .order_by(Chat.created_at.desc())
            .limit(5)
            .all()
        )

        return {
            "statistics": {
                "papers": papers,
                "reports": reports,
                "chats": chats,
                "chunks": chunks
            },

            "recent_papers": [
                {
                    "id": paper.id,
                    "title": paper.title,
                    "pages": paper.total_pages,
                    "status": paper.status,
                    "uploaded_at": paper.created_at
                }
                for paper in recent_papers
            ],

            "recent_reports": [
                {
                    "id": report.id,
                    "paper_id": report.paper_id,
                    "type": report.report_type,
                    "title": report.title,
                    "created_at": report.created_at
                }
                for report in recent_reports
            ],

            "recent_chats": [
                {
                    "id": chat.id,
                    "paper_id": chat.paper_id,
                    "question": chat.question,
                    "created_at": chat.created_at
                }
                for chat in recent_chats
            ]
        }
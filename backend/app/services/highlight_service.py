from sqlalchemy.orm import Session

from app.models.highlight import Highlight


class HighlightService:

    def create(
        self,
        db: Session,
        user_id: int,
        data
    ):
        highlight = Highlight(
            user_id=user_id,
            paper_id=data.paper_id,
            page=data.page,
            selected_text=data.selected_text,
            start_offset=data.start_offset,
            end_offset=data.end_offset,
            color=data.color
        )

        db.add(highlight)
        db.commit()
        db.refresh(highlight)

        return highlight

    def get_paper_highlights(
        self,
        db: Session,
        user_id: int,
        paper_id: int
    ):
        return (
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

    def update(
        self,
        db: Session,
        user_id: int,
        highlight_id: int,
        color: str
    ):
        highlight = (
            db.query(Highlight)
            .filter(
                Highlight.id == highlight_id,
                Highlight.user_id == user_id
            )
            .first()
        )

        if not highlight:
            return None

        highlight.color = color

        db.commit()
        db.refresh(highlight)

        return highlight

    def delete(
        self,
        db: Session,
        user_id: int,
        highlight_id: int
    ):
        highlight = (
            db.query(Highlight)
            .filter(
                Highlight.id == highlight_id,
                Highlight.user_id == user_id
            )
            .first()
        )

        if not highlight:
            return False

        db.delete(highlight)
        db.commit()

        return True
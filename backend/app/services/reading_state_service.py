from sqlalchemy.orm import Session
from sqlalchemy.sql import func

from app.models.paper_reading_state import PaperReadingState


class ReadingStateService:

    def get_state(
        self,
        db: Session,
        user_id: int,
        paper_id: int
    ):

        return (
            db.query(PaperReadingState)
            .filter(
                PaperReadingState.user_id == user_id,
                PaperReadingState.paper_id == paper_id
            )
            .first()
        )

    def open_workspace(
        self,
        db: Session,
        user_id: int,
        paper_id: int
    ):

        state = self.get_state(
            db=db,
            user_id=user_id,
            paper_id=paper_id
        )

        if not state:
            state = PaperReadingState(
                user_id=user_id,
                paper_id=paper_id
            )

            db.add(state)

        state.last_opened = func.now()

        db.commit()
        db.refresh(state)

        return state

    def update(
        self,
        db: Session,
        user_id: int,
        paper_id: int,
        current_page: int,
        scroll_position: float,
        zoom_level: float
    ):

        state = self.get_state(
            db=db,
            user_id=user_id,
            paper_id=paper_id
        )

        if not state:
            state = PaperReadingState(
                user_id=user_id,
                paper_id=paper_id
            )

            db.add(state)

        state.current_page = current_page
        state.scroll_position = scroll_position
        state.zoom_level = zoom_level
        state.last_opened = func.now()

        db.commit()
        db.refresh(state)

        return state

    def get_last_opened(
        self,
        db: Session,
        user_id: int
    ):

        return (
            db.query(PaperReadingState)
            .filter(
                PaperReadingState.user_id == user_id
            )
            .order_by(
                PaperReadingState.last_opened.desc()
            )
            .all()
        )
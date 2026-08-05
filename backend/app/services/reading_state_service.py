from sqlalchemy.orm import Session
from app.models.paper_reading_state import PaperReadingState

class ReadingStateService:
    def open_workspace(self,db: Session,user_id: int,paper_id: int):
        state = (db.query(PaperReadingState).filter(
                PaperReadingState.user_id == user_id,
                PaperReadingState.paper_id == paper_id
            )
            .first()
        )
        if not state:
            state = PaperReadingState(
                user_id=user_id,
                paper_id=paper_id
            )
            db.add(state)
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
        state = (
            db.query(PaperReadingState)
            .filter(
                PaperReadingState.user_id == user_id,
                PaperReadingState.paper_id == paper_id
            )
            .first()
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
        db.commit()
        db.refresh(state)
        return state
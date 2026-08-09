from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    Float,
    DateTime,
    ForeignKey,
    UniqueConstraint
)
from sqlalchemy.orm import relationship

from app.database.database import Base


class PaperReadingState(Base):

    __tablename__ = "paper_reading_states"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    paper_id = Column(
        Integer,
        ForeignKey("papers.id", ondelete="CASCADE"),
        nullable=False
    )

    current_page = Column(
        Integer,
        default=1,
        nullable=False
    )

    scroll_position = Column(
        Float,
        default=0.0,
        nullable=False
    )

    zoom_level = Column(
        Float,
        default=1.0,
        nullable=False
    )

    last_opened = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False
    )

    user = relationship(
        "User",
        back_populates="reading_states"
    )

    paper = relationship(
        "Paper",
        back_populates="reading_states"
    )

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "paper_id",
            name="unique_user_paper_reading_state"
        ),
    )
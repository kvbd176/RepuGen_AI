from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    full_name = Column(String(100), nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    papers = relationship("Paper", back_populates="user", cascade="all, delete")
    notes = relationship("Note",back_populates="user",cascade="all, delete-orphan")
    highlights = relationship("Highlight",back_populates="user",cascade="all, delete-orphan")
    reading_states = relationship("PaperReadingState",back_populates="user",cascade="all, delete-orphan")
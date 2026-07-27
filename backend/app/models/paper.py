from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.database import Base


class Paper(Base):
    __tablename__ = "papers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    title = Column(String(255), nullable=False)
    filename = Column(String(255), nullable=False)
    filepath = Column(String, nullable=False)
    file_size = Column(Integer)
    total_pages = Column(Integer)
    status = Column(String(30), default="Uploaded")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    comparison_paper_id = Column(Integer,ForeignKey("papers.id", ondelete="CASCADE"),nullable=True)

    user = relationship("User", back_populates="papers")
    chunks = relationship("Chunk", back_populates="paper", cascade="all, delete-orphan")
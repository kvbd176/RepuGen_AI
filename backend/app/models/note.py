from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Text
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database.database import Base

class Note(Base):
    __tablename__ = "notes"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer,ForeignKey("users.id", ondelete="CASCADE"))
    paper_id = Column(Integer,ForeignKey("papers.id", ondelete="CASCADE"))
    page = Column(Integer, nullable=False)
    selected_text = Column(Text,nullable=False)
    start_offset = Column(Integer, nullable=True)
    end_offset = Column(Integer, nullable=True)
    note = Column(Text,nullable=False)
    color = Column(String(30),default="#FFF7CC")
    created_at = Column(DateTime(timezone=True),server_default=func.now())
    updated_at = Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
    user = relationship("User",back_populates="notes")
    paper = relationship("Paper",back_populates="notes")
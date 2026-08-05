from sqlalchemy import (Column,Integer,ForeignKey,DateTime,Float)
from sqlalchemy.sql import func
from app.database.database import Base

class PaperReadingState(Base):
    __tablename__ = "paper_reading_states"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer,ForeignKey("users.id", ondelete="CASCADE"),nullable=False)
    paper_id = Column(Integer,ForeignKey("papers.id", ondelete="CASCADE"),nullable=False)
    current_page = Column(Integer,default=1)
    scroll_position = Column(Float,default=0)
    zoom_level = Column(Float,default=1)
    last_opened = Column(DateTime(timezone=True),server_default=func.now())
    updated_at = Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
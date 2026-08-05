from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database.database import Base

class GeneratedOutput(Base):
    __tablename__ = "generated_outputs"
    id = Column(Integer, primary_key=True, index=True)
    paper_id = Column(Integer,ForeignKey("papers.id", ondelete="CASCADE"),nullable=False,index=True,)
    module = Column(String,nullable=False,index=True,)
    title = Column(String,nullable=False,)
    content = Column(Text,nullable=False,)
    version = Column(Integer,default=1,nullable=False,)
    status = Column(String,default="completed",nullable=False,)
    created_at = Column(DateTime(timezone=True),server_default=func.now(),)
    updated_at = Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),)
    paper = relationship("Paper", back_populates="generated_outputs")
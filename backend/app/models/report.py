from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import JSON
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database.database import Base


class Report(Base):
    __tablename__ = "reports"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer,ForeignKey("users.id", ondelete="CASCADE"),nullable=False)
    paper_id = Column(Integer,ForeignKey("papers.id", ondelete="CASCADE"),nullable=True)
    comparison_paper_id = Column(Integer,ForeignKey("papers.id", ondelete="CASCADE"),nullable=True)
    report_type = Column(String(50),nullable=False)
    title = Column(String(255),nullable=False)
    content = Column(Text,nullable=False)
    sections = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True),server_default=func.now())
    user = relationship("User")
    paper = relationship("Paper",foreign_keys=[paper_id],back_populates="reports")
    comparison_paper = relationship("Paper",foreign_keys=[comparison_paper_id])
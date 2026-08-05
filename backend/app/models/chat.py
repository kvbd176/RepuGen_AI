from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import ForeignKey
from sqlalchemy import JSON
from sqlalchemy import TEXT
from sqlalchemy import DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database.database import Base


class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer,ForeignKey("users.id", ondelete="CASCADE"))
    paper_id = Column(Integer,ForeignKey("papers.id", ondelete="CASCADE"))
    question = Column(TEXT,nullable=False)
    answer = Column(TEXT,nullable=False)
    citations = Column(JSON,nullable=True)
    created_at = Column(DateTime(timezone=True),server_default=func.now())
    user = relationship("User")
    paper = relationship("Paper",back_populates="chats")
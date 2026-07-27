from pydantic import BaseModel
from datetime import datetime


class ChatRequest(BaseModel):
    paper_id: int
    question: str


class CitationResponse(BaseModel):
    page: int
    chunk_id: int
    score: float
    confidence: str


class ChatResponse(BaseModel):
    answer: str
    citations: list[CitationResponse]


class ChatHistoryResponse(BaseModel):
    id: int
    paper_id: int
    question: str
    answer: str
    created_at: datetime

    class Config:
        from_attributes = True
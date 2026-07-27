from pydantic import BaseModel


class RetrievalRequest(BaseModel):
    paper_id: int
    query: str
    top_k: int = 5


class RetrievalResult(BaseModel):
    chunk_id: int
    page: int
    score: float
    text: str
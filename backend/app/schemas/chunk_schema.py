from datetime import datetime

from pydantic import BaseModel


class ChunkResponse(BaseModel):
    id: int
    paper_id: int
    page: int
    word_count: int
    embedding_created: bool
    created_at: datetime

    class Config:
        from_attributes = True
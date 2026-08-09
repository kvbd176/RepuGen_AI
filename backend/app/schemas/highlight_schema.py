from datetime import datetime

from pydantic import BaseModel


class HighlightCreate(BaseModel):
    paper_id: int
    page: int
    selected_text: str
    start_offset: int
    end_offset: int
    color: str = "#FFE066"


class HighlightUpdate(BaseModel):
    color: str


class HighlightResponse(BaseModel):
    id: int
    paper_id: int
    page: int
    selected_text: str
    start_offset: int
    end_offset: int
    color: str
    created_at: datetime

    class Config:
        from_attributes = True
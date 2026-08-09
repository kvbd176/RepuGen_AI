from datetime import datetime

from pydantic import BaseModel


class NoteCreate(BaseModel):
    paper_id: int
    page: int
    selected_text: str
    start_offset: int | None = None
    end_offset: int | None = None
    note: str
    color: str = "#FFF7CC"


class NoteUpdate(BaseModel):
    note: str
    color: str = "#FFF7CC"


class NoteResponse(BaseModel):
    id: int
    paper_id: int
    page: int
    selected_text: str
    start_offset: int | None
    end_offset: int | None
    note: str
    color: str
    created_at: datetime

    class Config:
        from_attributes = True
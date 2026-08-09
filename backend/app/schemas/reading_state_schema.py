from datetime import datetime
from pydantic import BaseModel

class ReadingStateBase(BaseModel):
    current_page: int = 1
    scroll_position: float = 0.0
    zoom_level: float = 1.0

class ReadingStateUpdate(ReadingStateBase):
    pass

class ReadingStateResponse(BaseModel):
    id: int
    user_id: int
    paper_id: int
    current_page: int
    scroll_position: float
    zoom_level: float
    last_opened: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
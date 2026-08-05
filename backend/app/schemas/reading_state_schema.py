from pydantic import BaseModel


class ReadingStateUpdate(BaseModel):
    current_page: int
    scroll_position: float
    zoom_level: float = 1


class ReadingStateResponse(BaseModel):
    paper_id: int
    current_page: int
    scroll_position: float
    zoom_level: float

    class Config:
        from_attributes = True
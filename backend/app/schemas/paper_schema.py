from datetime import datetime

from pydantic import BaseModel


class PaperResponse(BaseModel):
    id: int
    title: str
    filename: str
    file_size: int | None = None
    total_pages: int | None = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
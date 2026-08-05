from datetime import datetime
from pydantic import BaseModel


class GeneratedOutputBase(BaseModel):
    module: str
    title: str
    content: str


class GeneratedOutputCreate(GeneratedOutputBase):
    paper_id: int


class GeneratedOutputUpdate(BaseModel):
    title: str | None = None
    content: str | None = None
    status: str | None = None


class GeneratedOutputResponse(GeneratedOutputBase):
    id: int
    paper_id: int
    version: int
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
from datetime import datetime

from pydantic import BaseModel


class ReportCreate(BaseModel):
    paper_id: int | None = None
    report_type: str
    title: str
    content: str
    comparison_paper_id: int | None = None


class ReportResponse(BaseModel):
    id: int
    paper_id: int | None
    report_type: str
    title: str
    content: str
    created_at: datetime
    comparison_paper_id: int | None = None

    class Config:
        from_attributes = True
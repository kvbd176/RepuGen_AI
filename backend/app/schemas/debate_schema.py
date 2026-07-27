from pydantic import BaseModel


class DebateResponse(BaseModel):
    report_id: int
    debate: str
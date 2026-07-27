from pydantic import BaseModel


class MentorResponse(BaseModel):
    report_id: int
    guidance: str
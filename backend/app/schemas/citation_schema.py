from pydantic import BaseModel


class CitationResponse(BaseModel):
    report_id: int
    trust_score: str
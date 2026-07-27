from pydantic import BaseModel


class EvolutionResponse(BaseModel):
    report_id: int
    evolution: str
from pydantic import BaseModel


class RoadmapResponse(BaseModel):
    report_id: int
    roadmap: str
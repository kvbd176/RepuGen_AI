from pydantic import BaseModel
from typing import Optional

class AIResponse(BaseModel):
    output_id: Optional[int] = None
    report_id: Optional[int] = None
    paper_id: Optional[int] = None
    title: Optional[str] = None
    content: Optional[str] = None
    version: Optional[int] = None
    cached: Optional[bool] = False
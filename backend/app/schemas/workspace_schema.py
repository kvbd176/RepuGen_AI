from pydantic import BaseModel
from typing import Any


class WorkspaceResponse(BaseModel):
    paper: dict[str, Any]
    outputs: dict[str, Any]
    notes: list[Any]
    highlights: list[Any]
    chat_history: list[Any]
    stats: dict[str, Any]
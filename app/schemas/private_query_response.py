from pydantic import BaseModel
from typing import Any

class PrivateAgentResponse(BaseModel):

    success: bool
    answer: str
    data: list[dict[str, Any]] | None = None
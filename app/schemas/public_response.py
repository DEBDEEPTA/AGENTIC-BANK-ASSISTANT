from pydantic import BaseModel

class PublicAgentResponse(BaseModel):
    answer: str
    retrieved_context: list[str]
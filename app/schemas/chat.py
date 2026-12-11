from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    tenant_id: str


class ChatResponse(BaseModel):
    answer: str
    tool_calls: list[str]
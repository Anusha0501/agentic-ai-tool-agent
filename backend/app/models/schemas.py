from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: str = Field(..., examples=["user", "assistant"])
    content: str


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    history: list[ChatMessage] = Field(default_factory=list)


class ToolCall(BaseModel):
    name: str
    input: str
    output: str


class ChatResponse(BaseModel):
    answer: str
    tool_calls: list[ToolCall] = Field(default_factory=list)

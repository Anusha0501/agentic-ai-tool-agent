from fastapi import APIRouter

from app.models.schemas import ChatRequest, ChatResponse
from app.services.agent import ToolUsingAgent

router = APIRouter()
agent = ToolUsingAgent()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    return await agent.run(request.message)

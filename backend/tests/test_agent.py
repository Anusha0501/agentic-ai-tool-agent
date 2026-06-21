import pytest

from app.services.agent import ToolUsingAgent


@pytest.mark.asyncio
async def test_agent_uses_calculator_tool():
    response = await ToolUsingAgent().run("What is 10 / 2 + 7?")
    assert response.tool_calls[0].name == "calculator"
    assert response.tool_calls[0].output == "12.0"

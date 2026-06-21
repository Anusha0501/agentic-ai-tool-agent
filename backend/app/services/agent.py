import re

from app.models.schemas import ChatResponse, ToolCall
from app.services.llm import LLMService
from app.tools.calculator import CalculatorTool
from app.tools.search import SearchTool
from app.tools.weather import WeatherTool


class ToolUsingAgent:
    def __init__(self) -> None:
        self.calculator = CalculatorTool()
        self.weather = WeatherTool()
        self.search = SearchTool()
        self.llm = LLMService()

    async def run(self, message: str) -> ChatResponse:
        tool_calls: list[ToolCall] = []
        lowered = message.lower()

        math_expression = self._extract_math_expression(message)
        if math_expression:
            output = self.calculator.run(math_expression)
            tool_calls.append(ToolCall(name=self.calculator.name, input=math_expression, output=output))

        if "weather" in lowered or "temperature" in lowered:
            location = self._extract_location(message)
            output = await self.weather.run(location)
            tool_calls.append(ToolCall(name=self.weather.name, input=location, output=output))

        if any(keyword in lowered for keyword in ["search", "latest", "news", "who is", "what is"]):
            output = await self.search.run(message)
            tool_calls.append(ToolCall(name=self.search.name, input=message, output=output))

        context = "\n".join(f"{call.name}({call.input}) -> {call.output}" for call in tool_calls)
        answer = await self.llm.answer(message, context)
        return ChatResponse(answer=answer, tool_calls=tool_calls)

    def _extract_math_expression(self, message: str) -> str | None:
        match = re.search(r"[-+*/().%\d\s]{3,}", message)
        if not match:
            return None
        expression = match.group(0).strip()
        return expression if any(char.isdigit() for char in expression) and any(op in expression for op in "+-*/%") else None

    def _extract_location(self, message: str) -> str:
        patterns = [r"in ([A-Za-z\s,]+)", r"for ([A-Za-z\s,]+)"]
        for pattern in patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                return match.group(1).strip(" ?.")
        return "New York"

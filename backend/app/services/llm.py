from app.core.config import settings


class LLMService:
    async def answer(self, message: str, context: str) -> str:
        if settings.llm_provider == "openai" and settings.openai_api_key:
            return await self._openai_answer(message, context)
        if settings.llm_provider == "gemini" and settings.google_api_key:
            return await self._gemini_answer(message, context)
        return self._offline_answer(message, context)

    async def _openai_answer(self, message: str, context: str) -> str:
        from langchain_openai import ChatOpenAI
        from langchain_core.messages import HumanMessage, SystemMessage

        llm = ChatOpenAI(model=settings.openai_model, api_key=settings.openai_api_key)
        response = await llm.ainvoke([
            SystemMessage(content="You are a concise tool-using assistant. Use provided tool observations faithfully."),
            HumanMessage(content=f"User question: {message}\n\nTool observations:\n{context}"),
        ])
        return str(response.content)

    async def _gemini_answer(self, message: str, context: str) -> str:
        from langchain_google_genai import ChatGoogleGenerativeAI
        from langchain_core.messages import HumanMessage, SystemMessage

        llm = ChatGoogleGenerativeAI(model=settings.gemini_model, google_api_key=settings.google_api_key)
        response = await llm.ainvoke([
            SystemMessage(content="You are a concise tool-using assistant. Use provided tool observations faithfully."),
            HumanMessage(content=f"User question: {message}\n\nTool observations:\n{context}"),
        ])
        return str(response.content)

    def _offline_answer(self, message: str, context: str) -> str:
        if context.strip():
            return f"I used the available tool information to answer: {context}"
        return f"Offline mode: I received your message, '{message}'. Configure OpenAI or Gemini keys for full LLM responses."

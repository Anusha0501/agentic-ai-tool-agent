from dataclasses import dataclass
import httpx

from app.core.config import settings


@dataclass(frozen=True)
class SearchTool:
    name: str = "search"
    description: str = "Searches the web with Tavily when TAVILY_API_KEY is configured."

    async def run(self, query: str) -> str:
        if not settings.tavily_api_key:
            return "Search tool is not configured. Add TAVILY_API_KEY to enable live search."

        payload = {"api_key": settings.tavily_api_key, "query": query, "max_results": 3, "search_depth": "basic"}
        async with httpx.AsyncClient(timeout=settings.request_timeout_seconds) as client:
            response = await client.post("https://api.tavily.com/search", json=payload)
            response.raise_for_status()
            data = response.json()

        results = data.get("results", [])
        if not results:
            return "No search results found."
        return "\n".join(f"- {item.get('title')}: {item.get('url')}" for item in results)

from dataclasses import dataclass
import httpx

from app.core.config import settings


@dataclass(frozen=True)
class WeatherTool:
    name: str = "weather"
    description: str = "Gets current weather for a city using WeatherAPI.com when WEATHER_API_KEY is configured."

    async def run(self, location: str) -> str:
        if not settings.weather_api_key:
            return "Weather tool is not configured. Add WEATHER_API_KEY to enable live weather."

        params = {"key": settings.weather_api_key, "q": location, "aqi": "no"}
        async with httpx.AsyncClient(timeout=settings.request_timeout_seconds) as client:
            response = await client.get("https://api.weatherapi.com/v1/current.json", params=params)
            response.raise_for_status()
            data = response.json()

        current = data["current"]
        place = data["location"]["name"]
        country = data["location"]["country"]
        return f"{place}, {country}: {current['temp_c']}°C, {current['condition']['text']}, humidity {current['humidity']}%."

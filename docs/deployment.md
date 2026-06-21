# Deployment Guide

## Backend on Render

1. Create a new Render Web Service from the GitHub repository.
2. Set the root directory to `backend`.
3. Use `pip install -r requirements.txt` as the build command.
4. Use `uvicorn app.main:app --host 0.0.0.0 --port $PORT` as the start command.
5. Add environment variables for `LLM_PROVIDER`, `OPENAI_API_KEY`, `GOOGLE_API_KEY`, `TAVILY_API_KEY`, `WEATHER_API_KEY`, and `CORS_ORIGINS`.

## Frontend on Vercel

1. Create a new Vercel project from the GitHub repository.
2. Set the root directory to `frontend`.
3. Set `VITE_API_BASE_URL` to the deployed Render backend URL.
4. Build with `npm run build` and output `dist`.

## Local Docker

Run both services locally with:

```bash
docker compose up --build
```

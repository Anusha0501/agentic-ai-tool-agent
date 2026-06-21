# Agentic AI Tool Agent

A production-ready learning project for building a Tool-Using AI Agent with React, FastAPI, LangChain-compatible model providers, OpenAI/Gemini, Tavily Search, Weather API, a safe Calculator Tool, and Docker.

## Architecture

```mermaid
flowchart TD
    User[User] --> Frontend[React Chat UI]
    Frontend -->|POST /api/chat| Backend[FastAPI Backend]
    Backend --> Agent[ToolUsingAgent]
    Agent --> LLM[OpenAI or Gemini via LangChain]
    Agent --> Calculator[Calculator Tool]
    Agent --> Weather[Weather API Tool]
    Agent --> Search[Tavily Search Tool]
```

## Quick Start

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Docker

```bash
docker compose up --build
```

## Environment Variables

Set these in `backend/.env` or your deployment platform:

- `LLM_PROVIDER`: `offline`, `openai`, or `gemini`
- `OPENAI_API_KEY`: OpenAI API key when using OpenAI
- `GOOGLE_API_KEY`: Google API key when using Gemini
- `TAVILY_API_KEY`: Tavily key for search
- `WEATHER_API_KEY`: WeatherAPI.com key for weather
- `CORS_ORIGINS`: comma-separated frontend origins

## Project Structure

- `backend/app/api`: FastAPI routes
- `backend/app/core`: configuration
- `backend/app/models`: request and response schemas
- `backend/app/services`: agent orchestration and LLM providers
- `backend/app/tools`: calculator, weather, and search tools
- `frontend/src/api`: browser API client
- `frontend/src/components`: React UI components
- `frontend/src/types`: shared TypeScript types
- `docs`: architecture, learning notes, deployment, and interview prep

## Documentation

- [Step 1: Project Architecture](docs/step-01-architecture.md)
- [Learning Notes](docs/learning-notes.md)
- [Deployment Guide](docs/deployment.md)
- [Interview Preparation](docs/interview-prep.md)

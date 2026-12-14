# ai-lab

Applied AI engineering learning project: a small FastAPI service that turns a
piece of text into a short summary using an LLM.

**Live demo:** https://ai-lab-iwip.onrender.com/docs

> Free hosting tier: the service sleeps after inactivity. The first request may
> take up to ~50 seconds while it wakes up.

## What it does

```
POST /summarize  {"text": "..."}  ->  {"summary": "..."}
```

The request goes through FastAPI -> Pydantic validation -> LLM client -> the
model -> back to the client. Invalid input is rejected before any LLM call.

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Liveness check, returns `{"status": "ok"}` |
| POST | `/summarize` | Summarize text, returns `{"summary": "..."}` |
| GET | `/docs` | Auto-generated interactive API docs |

## Stack

- Python 3.11, `uv` for dependencies
- FastAPI + Pydantic for the HTTP layer and validation
- OpenAI SDK pointed at Google Gemini's OpenAI-compatible endpoint
- pytest for tests (LLM is mocked, no paid calls)
- Docker for packaging, Render for hosting

## Run locally

```powershell
cd C:\Users\A\ai-lab

# 1. Create the env file and put your key into it
Copy-Item .env.example .env

# 2. Start the service
uv run uvicorn app:app --reload
```

Then open http://127.0.0.1:8000/docs.

## Run with Docker

```powershell
docker build -t ai-lab .
docker run --rm -p 8001:8000 -e GEMINI_API_KEY=%GEMINI_API_KEY% ai-lab
```

Open http://127.0.0.1:8001/docs.

## Tests

```powershell
uv run pytest
```

The LLM client is replaced with a stub, so tests are fast, free and offline.

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `LLM_API_KEY` / `GEMINI_API_KEY` | - | API key (required) |
| `LLM_BASE_URL` | Gemini OpenAI-compatible URL | Provider endpoint |
| `LLM_MODEL` | `gemini-3.1-flash-lite` | Model name |
| `PORT` | `8000` | Port the server listens on |

Secrets live in `.env` locally and in the hosting panel in production. They are
never committed to git.

## Project layout

```
app.py          FastAPI app, routes and error mapping
llm.py          LLM client and summarize_text()
tests/          API tests with a mocked LLM
Dockerfile      Container image
hello_llm.py    Day 1 script: first real LLM call
```

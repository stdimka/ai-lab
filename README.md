# ai-lab

Learning project: from Python backend to applied AI engineer.

## Day 1 goal

Make one real LLM call and understand every line that makes it work.

## Setup

```powershell
# 1. Go to the project
cd C:\Users\A\ai-lab

# 2. Create local env file
Copy-Item .env.example .env

# 3. Put your key into .env (or rely on GEMINI_API_KEY already set)
#    LLM_API_KEY=...

# 4. Check config without spending tokens
uv run python hello_llm.py --dry-run

# 5. First real call
uv run python hello_llm.py
```

## What happens

1. `load_dotenv()` reads `.env`.
2. `OpenAI(...)` creates a client for any OpenAI-compatible endpoint.
3. `chat.completions.create(...)` sends system + user messages.
4. The response contains text and token usage.

## Day 1 exercise

Change the prompt and `temperature` in `hello_llm.py`, run twice, and compare
the answers. Then answer in your own words:

- What is a token?
- What does `temperature=0.2` change?
- Why is the API key kept in `.env` and not in code?

## Next

Day 2: wrap the response into a Pydantic model `Summary`.

from pydantic import BaseModel
from llm import summarize_text
from fastapi import FastAPI, HTTPException
from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    RateLimitError,
)
app = FastAPI()
class SummarizeRequest(BaseModel):
    text: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.post("/summarize")
def summarize(request: SummarizeRequest) -> dict[str, str]:
    try:
        summary = summarize_text(request.text)
    except APITimeoutError:
        raise HTTPException(status_code=504, detail="LLM request timed out")
    except RateLimitError:
        raise HTTPException(status_code=429, detail="LLM rate limit exceeded")
    except APIConnectionError:
        raise HTTPException(status_code=502, detail="Cannot reach LLM provider")
    except APIStatusError:
        raise HTTPException(status_code=502, detail="LLM provider returned an error")

    return {"summary": summary}
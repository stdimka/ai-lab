"""LLM client and summarization function."""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

BASE_URL = os.getenv(
    "LLM_BASE_URL",
    "https://generativelanguage.googleapis.com/v1beta/openai/",
)
MODEL = os.getenv("LLM_MODEL", "gemini-3.1-flash-lite")

SYSTEM_PROMPT = (
    "Ты помощник, который делает краткое резюме текста. "
    "Ответь одним абзацем на русском языке."
)


def _client() -> OpenAI:
    api_key = os.getenv("LLM_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("LLM_API_KEY or GEMINI_API_KEY is not set")
    return OpenAI(
        api_key=api_key,
        base_url=BASE_URL,
        timeout=30.0,
        max_retries=2,
    )


def summarize_text(text: str) -> str:
    response = _client().chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text},
        ],
        temperature=0.2,
    )
    content = response.choices[0].message.content
    if not content:
        raise RuntimeError("LLM returned an empty response")
    return content.strip()
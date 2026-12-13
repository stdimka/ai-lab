"""Day 1: first LLM call through an OpenAI-compatible API.

Run:
    uv run python hello_llm.py
    uv run python hello_llm.py --prompt "What is RAG in one sentence?"
    uv run python hello_llm.py --dry-run
"""

from __future__ import annotations

import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

DEFAULT_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
DEFAULT_MODEL = "gemini-3.1-flash-lite"
DEFAULT_PROMPT = "Explain in one sentence what a token is in an LLM."


def build_client() -> tuple[OpenAI, str]:
    api_key = os.getenv("LLM_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        sys.exit("No API key. Put LLM_API_KEY=... into .env or set GEMINI_API_KEY.")

    base_url = os.getenv("LLM_BASE_URL", DEFAULT_BASE_URL)
    model = os.getenv("LLM_MODEL", DEFAULT_MODEL)
    return OpenAI(api_key=api_key, base_url=base_url), model


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", default=DEFAULT_PROMPT)
    parser.add_argument("--model", default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    client, model = build_client()
    model = args.model or model

    if args.dry_run:
        print(f"OK: config loaded. model={model}")
        print(f"prompt={args.prompt!r}")
        return

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": args.prompt},
        ],
        temperature=0.2,
    )

    print(response.choices[0].message.content)
    if response.usage:
        print(
            f"\nmodel={response.model} "
            f"prompt_tokens={response.usage.prompt_tokens} "
            f"completion_tokens={response.usage.completion_tokens} "
            f"total_tokens={response.usage.total_tokens}"
        )


if __name__ == "__main__":
    main()

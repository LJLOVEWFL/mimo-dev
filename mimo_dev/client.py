"""Lightweight async MiMo API client."""

from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path

import httpx

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def _get_config() -> dict:
    return {
        "api_key": os.getenv("MIMO_API_KEY", ""),
        "base_url": os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1"),
        "model": os.getenv("MIMO_MODEL", "mimo-v2.5"),
    }


async def ask(
    prompt: str,
    *,
    system: str = "You are a helpful coding assistant.",
    model: str | None = None,
    temperature: float = 0.3,
    max_tokens: int = 4096,
) -> str:
    """Send a prompt to MiMo API and return the response text."""
    cfg = _get_config()
    if not cfg["api_key"]:
        raise ValueError("MIMO_API_KEY is not set. Copy .env.example to .env and fill in your key.")

    payload = {
        "model": model or cfg["model"],
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    for attempt in range(3):
        try:
            async with httpx.AsyncClient(timeout=60) as client:
                resp = await client.post(
                    f"{cfg['base_url']}/chat/completions",
                    json=payload,
                    headers={"Authorization": f"Bearer {cfg['api_key']}"},
                )
                resp.raise_for_status()
                data = resp.json()
                return data["choices"][0]["message"]["content"]
        except (httpx.HTTPStatusError, httpx.ConnectError) as e:
            if attempt < 2:
                await asyncio.sleep(2 ** attempt)
            else:
                raise RuntimeError(f"API request failed: {e}")


def ask_sync(prompt: str, **kwargs) -> str:
    """Synchronous wrapper for ask()."""
    return asyncio.run(ask(prompt, **kwargs))


def read_file(path: str) -> str:
    """Read a file and return its content."""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {path}")
    return p.read_text(encoding="utf-8", errors="replace")

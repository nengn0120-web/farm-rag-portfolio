from __future__ import annotations

from collections.abc import AsyncIterator
import json
import httpx

from .config import Settings


class LLMStreamError(RuntimeError):
    """Raised when the upstream OpenAI-compatible provider fails or times out."""


async def stream_openai_compatible(
    client: httpx.AsyncClient,
    settings: Settings,
    messages: list[dict[str, str]],
) -> AsyncIterator[str]:
    """Streams delta content chunks from any OpenAI-compatible /chat/completions endpoint."""
    url = f"{settings.llm_base_url.rstrip('/')}/chat/completions"
    headers = {
        "Authorization": f"Bearer {settings.llm_api_key}",
        "Content-Type": "application/json",
        "Accept": "text/event-stream",
    }
    payload = {
        "model": settings.llm_model,
        "messages": messages,
        "stream": True,
        "max_tokens": settings.llm_max_tokens,
        "temperature": settings.llm_temperature,
    }

    try:
        async with client.stream(
            "POST",
            url,
            headers=headers,
            json=payload,
            timeout=settings.llm_timeout_seconds,
        ) as response:
            if response.status_code >= 400:
                body = (await response.aread()).decode("utf-8", errors="ignore")[:240]
                raise LLMStreamError(f"Upstream HTTP {response.status_code}: {body}")

            async for raw_line in response.aiter_lines():
                line = raw_line.strip()
                if not line or not line.startswith("data:"):
                    continue
                data = line[5:].strip()
                if data == "[DONE]":
                    break
                try:
                    event = json.loads(data)
                except json.JSONDecodeError:
                    continue

                choices = event.get("choices") or []
                if not choices:
                    continue
                delta = choices[0].get("delta") or {}
                content = delta.get("content")
                if content:
                    yield str(content)
    except httpx.HTTPError as exc:
        raise LLMStreamError(f"Upstream network error: {exc}") from exc

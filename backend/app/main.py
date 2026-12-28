from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
import json
import logging
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
import httpx
from pydantic import BaseModel, Field

from .config import Settings, get_settings
from .guardrails import (
    BUDGET_FALLBACK,
    NETWORK_FALLBACK,
    PRESET_STATIC_FALLBACKS,
    build_system_prompt,
    check_low_relevance_unknown,
    classify_pre_llm,
    scrub_sensitive_output,
)
from .knowledge import KnowledgeStore
from .llm import LLMStreamError, stream_openai_compatible
from .rate_limit import TokenGuardManager


logger = logging.getLogger("farm_portfolio.rag")


class HistoryItem(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(default="", max_length=2000)


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=1000)
    preset_key: str | None = Field(default=None, max_length=64)
    history: list[HistoryItem] = Field(default_factory=list, max_length=20)


def _sse_data(payload: dict | str) -> str:
    if isinstance(payload, str):
        return f"data: {payload}\n\n"
    return f"data: {json.dumps(payload, ensure_ascii=False)}\n\n"


async def _stream_static_text(
    text: str,
    follow_up_suggestions: tuple[str, ...] = (),
    chunk_size: int = 4,
    delay_sec: float = 0.012,
) -> AsyncIterator[str]:
    clean = scrub_sensitive_output(text)
    for i in range(0, len(clean), chunk_size):
        yield _sse_data({"delta": clean[i : i + chunk_size]})
        if delay_sec > 0:
            await asyncio.sleep(delay_sec)
    if follow_up_suggestions:
        yield _sse_data({"follow_up_suggestions": list(follow_up_suggestions)})
    yield _sse_data("[DONE]")


def _extract_client_ip(request: Request, trust_proxy: bool) -> str:
    if trust_proxy:
        forwarded_for = request.headers.get("x-forwarded-for")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        real_ip = request.headers.get("x-real-ip")
        if real_ip:
            return real_ip.strip()
    return request.client.host if request.client else "unknown"


def create_app(custom_settings: Settings | None = None) -> FastAPI:
    settings = custom_settings or get_settings()
    knowledge_store = KnowledgeStore(settings.knowledge_dir)
    token_guard = TokenGuardManager(
        per_minute=settings.rate_limit_per_minute,
        per_day=settings.rate_limit_per_day,
        daily_global_token_budget=settings.daily_global_token_budget,
        preset_cache_ttl_seconds=settings.preset_cache_ttl_seconds,
    )

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.http_client = httpx.AsyncClient(
            limits=httpx.Limits(max_connections=30, max_keepalive_connections=10)
        )
        knowledge_store.reload(force=True)
        yield
        await app.state.http_client.aclose()

    app = FastAPI(
        title="Kira's Farm Portfolio RAG API",
        version="1.0.0",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=False,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["Content-Type"],
    )

    app.state.settings = settings
    app.state.knowledge = knowledge_store
    app.state.token_guard = token_guard

    @app.get("/api/health")
    async def health() -> dict:
        knowledge_store.reload(force=False)
        return {
            "status": "ok",
            "knowledge_files": knowledge_store.file_count,
            "knowledge_chunks": knowledge_store.chunk_count,
            "llm_configured": settings.is_llm_configured,
            "daily_budget_remaining_ratio": token_guard.budget_remaining_ratio,
        }

    @app.post("/api/chat")
    async def chat(payload: ChatRequest, request: Request) -> StreamingResponse:
        # Layer 1: Input normalization & hard character limit
        user_message = payload.message.strip()
        if not user_message:
            raise HTTPException(status_code=400, detail="问题内容不能为空哦～")
        if len(user_message) > settings.max_input_chars:
            user_message = user_message[: settings.max_input_chars]

        # Layer 4: Per-IP sliding window rate limit
        client_ip = _extract_client_ip(request, settings.trust_proxy_headers)
        allowed, limit_msg = token_guard.check_ip_rate_limit(client_ip)
        if not allowed:
            raise HTTPException(status_code=429, detail=limit_msg)

        preset_key = payload.preset_key.strip() if payload.preset_key else None
        sse_headers = {
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        }

        # Anti-hallucination Tier 1 & Tier 2: Hard intercept (zero LLM tokens)
        pre_decision = classify_pre_llm(user_message, preset_key=preset_key)
        if pre_decision.tier != "allow" and pre_decision.reply:
            return StreamingResponse(
                _stream_static_text(pre_decision.reply),
                media_type="text/event-stream",
                headers=sse_headers,
            )

        # Layer 5A: Preset cache hit (zero LLM tokens)
        if preset_key:
            cached = token_guard.get_cached_preset(preset_key)
            if cached:
                return StreamingResponse(
                    _stream_static_text(cached),
                    media_type="text/event-stream",
                    headers=sse_headers,
                )

        # Retrieve relevant chunks from the 4 Markdown knowledge files
        context, top_score = knowledge_store.retrieve(
            query=user_message,
            preset_key=preset_key,
            max_chars=settings.max_context_chars,
        )

        # Anti-hallucination Tier 3: Unknown detail fast-path with follow-up chips
        unknown_decision = check_low_relevance_unknown(
            message=user_message,
            top_score=top_score,
            preset_key=preset_key,
        )
        if unknown_decision.tier == "unknown" and unknown_decision.reply:
            return StreamingResponse(
                _stream_static_text(
                    unknown_decision.reply,
                    follow_up_suggestions=unknown_decision.follow_up_suggestions,
                ),
                media_type="text/event-stream",
                headers=sse_headers,
            )

        # Anti-hallucination Tier 4: Static protection when LLM key is unset
        if not settings.is_llm_configured:
            if preset_key and preset_key in PRESET_STATIC_FALLBACKS:
                return StreamingResponse(
                    _stream_static_text(PRESET_STATIC_FALLBACKS[preset_key]),
                    media_type="text/event-stream",
                    headers=sse_headers,
                )
            return StreamingResponse(
                _stream_static_text(NETWORK_FALLBACK),
                media_type="text/event-stream",
                headers=sse_headers,
            )

        # Layer 5B: Global daily token budget circuit breaker
        if not token_guard.has_global_budget():
            fallback = (
                PRESET_STATIC_FALLBACKS[preset_key]
                if preset_key and preset_key in PRESET_STATIC_FALLBACKS
                else BUDGET_FALLBACK
            )
            return StreamingResponse(
                _stream_static_text(fallback),
                media_type="text/event-stream",
                headers=sse_headers,
            )

        # Layer 2: Truncate conversation history window
        max_hist_messages = settings.max_history_turns * 2
        trimmed_history = payload.history[-max_hist_messages:] if max_hist_messages > 0 else []

        system_prompt = build_system_prompt(
            qa_style=knowledge_store.qa_style_text,
            retrieved_context=context,
            user_message=user_message,
        )

        messages: list[dict[str, str]] = [{"role": "system", "content": system_prompt}]
        for item in trimmed_history:
            content = item.content.strip()
            if content:
                messages.append(
                    {
                        "role": item.role,
                        "content": content[: settings.max_history_msg_chars],
                    }
                )
        messages.append({"role": "user", "content": user_message})

        # Estimate input token cost
        token_guard.record_tokens(sum(len(m["content"]) for m in messages))

        async def event_generator() -> AsyncIterator[str]:
            collected: list[str] = []
            try:
                async for delta in stream_openai_compatible(
                    client=app.state.http_client,
                    settings=settings,
                    messages=messages,
                ):
                    safe_delta = scrub_sensitive_output(delta)
                    collected.append(safe_delta)
                    yield _sse_data({"delta": safe_delta})

                full_reply = "".join(collected)
                token_guard.record_tokens(len(full_reply))
                if preset_key and full_reply.strip():
                    token_guard.set_cached_preset(preset_key, full_reply)
                yield _sse_data("[DONE]")
            except LLMStreamError as exc:
                logger.warning("LLM stream failed, falling back safely: %s", exc)
                if not collected:
                    fallback = (
                        PRESET_STATIC_FALLBACKS[preset_key]
                        if preset_key and preset_key in PRESET_STATIC_FALLBACKS
                        else NETWORK_FALLBACK
                    )
                    async for chunk in _stream_static_text(fallback, delay_sec=0.0):
                        yield chunk
                else:
                    yield _sse_data("[DONE]")

        return StreamingResponse(
            event_generator(),
            media_type="text/event-stream",
            headers=sse_headers,
        )

    return app


app = create_app()

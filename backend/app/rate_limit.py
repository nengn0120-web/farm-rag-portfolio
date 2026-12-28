from __future__ import annotations

from collections import defaultdict, deque
from datetime import date
import time


class TokenGuardManager:
    """Implements Layers 4 & 5 of the 5-layer token cost protection strategy:
    - Layer 4: Per-IP sliding window rate limiting (per-minute & per-day)
    - Layer 5: Global daily estimated token budget circuit breaker + preset response cache
    """

    def __init__(
        self,
        per_minute: int,
        per_day: int,
        daily_global_token_budget: int,
        preset_cache_ttl_seconds: int,
    ) -> None:
        self.per_minute = per_minute
        self.per_day = per_day
        self.daily_global_token_budget = daily_global_token_budget
        self.preset_cache_ttl_seconds = preset_cache_ttl_seconds

        self._minute_buckets: dict[str, deque[float]] = defaultdict(deque)
        self._day_counts: dict[str, int] = defaultdict(int)
        self._day_marker: date = date.today()
        self._daily_tokens_used: int = 0
        self._preset_cache: dict[str, tuple[float, str]] = {}

    def _rollover_day_if_needed(self) -> None:
        today = date.today()
        if today != self._day_marker:
            self._day_marker = today
            self._day_counts.clear()
            self._daily_tokens_used = 0

    def check_ip_rate_limit(self, client_ip: str) -> tuple[bool, str | None]:
        """Returns (allowed, error_message)."""
        self._rollover_day_if_needed()
        now = time.monotonic()

        bucket = self._minute_buckets[client_ip]
        while bucket and now - bucket[0] > 60.0:
            bucket.popleft()

        if len(bucket) >= self.per_minute:
            return (
                False,
                "提问太快啦，数字分身先喘口气 🥕 请稍等几十秒再试，或者先往下滑看看项目卡片～",
            )

        if self._day_counts[client_ip] >= self.per_day:
            return (
                False,
                "今天聊得真开心！你今天的提问次数已达上限，欢迎直接扫底部微信二维码或发邮件找 Kira 本人深入聊～",
            )

        bucket.append(now)
        self._day_counts[client_ip] += 1
        return True, None

    def has_global_budget(self, estimated_cost: int = 600) -> bool:
        self._rollover_day_if_needed()
        return (self._daily_tokens_used + estimated_cost) <= self.daily_global_token_budget

    def record_tokens(self, text_chars: int) -> None:
        """Conservative token estimation (~1 token per 1.5 Chinese/mixed chars)."""
        self._rollover_day_if_needed()
        estimated = max(1, int(text_chars / 1.5))
        self._daily_tokens_used += estimated

    @property
    def budget_remaining_ratio(self) -> float:
        self._rollover_day_if_needed()
        remaining = max(0, self.daily_global_token_budget - self._daily_tokens_used)
        return round(remaining / max(self.daily_global_token_budget, 1), 4)

    def get_cached_preset(self, preset_key: str) -> str | None:
        entry = self._preset_cache.get(preset_key)
        if not entry:
            return None
        expires_at, content = entry
        if time.monotonic() > expires_at:
            self._preset_cache.pop(preset_key, None)
            return None
        return content

    def set_cached_preset(self, preset_key: str, content: str) -> None:
        if content.strip():
            self._preset_cache[preset_key] = (
                time.monotonic() + self.preset_cache_ttl_seconds,
                content,
            )

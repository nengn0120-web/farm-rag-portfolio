from functools import lru_cache
from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


BACKEND_ROOT = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Application settings loaded from environment variables or backend/.env."""

    model_config = SettingsConfigDict(
        env_file=str(BACKEND_ROOT / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # OpenAI-compatible LLM provider configuration
    llm_api_key: str = Field(default="", description="API key for OpenAI-compatible provider")
    llm_base_url: str = Field(
        default="https://api.deepseek.com/v1",
        description="OpenAI-compatible base URL (without /chat/completions)",
    )
    llm_model: str = Field(default="deepseek-chat", description="Model identifier")
    llm_timeout_seconds: float = Field(default=30.0, ge=5.0, le=120.0)
    llm_temperature: float = Field(default=0.3, ge=0.0, le=1.2)

    # Layer 1-3: Input, history, context, and output token caps
    max_input_chars: int = Field(default=300, ge=50, le=1000)
    max_history_turns: int = Field(default=3, ge=0, le=8)
    max_history_msg_chars: int = Field(default=300, ge=80, le=800)
    max_context_chars: int = Field(default=3600, ge=800, le=8000)
    llm_max_tokens: int = Field(default=450, ge=100, le=1200)

    # Layer 4: Per-IP sliding window rate limits
    rate_limit_per_minute: int = Field(default=10, ge=1, le=120)
    rate_limit_per_day: int = Field(default=60, ge=5, le=1000)

    # Layer 5: Global daily token budget & preset cache TTL
    daily_global_token_budget: int = Field(default=200_000, ge=5_000)
    preset_cache_ttl_seconds: int = Field(default=3600, ge=60, le=86400)

    # Knowledge base & CORS
    knowledge_dir: str = Field(default=str(BACKEND_ROOT / "knowledge"))
    cors_origins: str = Field(default="http://localhost:5175,http://127.0.0.1:5175")
    trust_proxy_headers: bool = Field(default=True)

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]

    @property
    def is_llm_configured(self) -> bool:
        key = self.llm_api_key.strip()
        return bool(key) and not key.startswith("sk-your-") and key != "your_api_key_here"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()

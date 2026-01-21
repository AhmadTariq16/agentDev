import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    app_name: str = "AI Agent API"
    app_version: str = "0.1.0"
    debug: bool = False
    log_level: str = "INFO"


def _env_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    # Loads variables from .env if present (already ignored by .gitignore)
    load_dotenv()

    return Settings(
        app_name=os.getenv("APP_NAME", Settings.app_name),
        app_version=os.getenv("APP_VERSION", Settings.app_version),
        debug=_env_bool(os.getenv("DEBUG"), Settings.debug),
        log_level=os.getenv("LOG_LEVEL", Settings.log_level),
    )


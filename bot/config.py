from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[1]


class BotSettings(BaseSettings):
    """Bot configuration for opening the Telegram Mini App."""

    bot_token: str = "CHANGE_ME"
    web_app_url: str = "https://your-public-domain.example/webapp/"

    model_config = SettingsConfigDict(
        env_file=str(BASE_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = BotSettings()

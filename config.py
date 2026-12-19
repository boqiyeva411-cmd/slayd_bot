import os
from dataclasses import dataclass, field

from dotenv import load_dotenv


# .env faylini yuklash
load_dotenv()


@dataclass
class Config:
    bot_token: str = field(
        default_factory=lambda: os.getenv("BOT_TOKEN", "")
    )

    gemini_api_key: str = field(
        default_factory=lambda: os.getenv("GEMINI_API_KEY", "")
    )

    pexels_api_key: str = field(
        default_factory=lambda: os.getenv("PEXELS_API_KEY", "")
    )

    database_url: str = field(
        default_factory=lambda: os.getenv("DATABASE_URL", "")
    )

    admin_ids: list[int] = field(
        default_factory=lambda: [
            int(x.strip())
            for x in os.getenv("ADMIN_IDS", "").split(",")
            if x.strip()
        ]
    )

    required_channels: list[str] = field(
        default_factory=lambda: [
            ch.strip()
            for ch in os.getenv("REQUIRED_CHANNELS", "").split(",")
            if ch.strip()
        ]
    )

    def validate(self) -> None:
        if not self.bot_token:
            raise ValueError("BOT_TOKEN is not set")

        if not self.gemini_api_key:
            raise ValueError("GEMINI_API_KEY is not set")

        if not self.pexels_api_key:
            raise ValueError("PEXELS_API_KEY is not set")

        if not self.database_url:
            raise ValueError("DATABASE_URL is not set")


config = Config()
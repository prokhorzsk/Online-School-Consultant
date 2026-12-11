"""Settings loaded from environment variables (or a local .env file)."""
import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

load_dotenv()


def _ids(raw: str) -> list[int]:
    return [int(x) for x in raw.replace(";", ",").split(",") if x.strip().lstrip("-").isdigit()]


@dataclass
class Config:
    BOT_TOKEN: str
    OPENAI_API_KEY: str
    ADMINS: list[int] = field(default_factory=list)
    APPLICATION_CHAT_ID: int = 0
    MANAGER_CHAT_ID: int = 0
    MAIN_SHEET_ID: str = ""
    COURSES_SHEET_ID: str = ""
    TARIFFS_SHEET_ID: str = ""
    CREDENTIALS_PATH: str = "bot/services/credentials.json"


def load_config() -> Config:
    return Config(
        BOT_TOKEN=os.getenv("BOT_TOKEN", ""),
        OPENAI_API_KEY=os.getenv("OPENAI_API_KEY", ""),
        ADMINS=_ids(os.getenv("ADMINS", "")),
        APPLICATION_CHAT_ID=int(os.getenv("APPLICATION_CHAT_ID", "0") or 0),
        MANAGER_CHAT_ID=int(os.getenv("MANAGER_CHAT_ID", "0") or 0),
        MAIN_SHEET_ID=os.getenv("MAIN_SHEET_ID", ""),
        COURSES_SHEET_ID=os.getenv("COURSES_SHEET_ID", ""),
        TARIFFS_SHEET_ID=os.getenv("TARIFFS_SHEET_ID", ""),
        CREDENTIALS_PATH=os.getenv("CREDENTIALS_PATH", "bot/services/credentials.json"),
    )

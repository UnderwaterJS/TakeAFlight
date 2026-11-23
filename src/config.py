from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator, BaseModel

class BotSettings(BaseModel):
    bot_token: str
    search_interval_minutes: int
    price_drop_percent: float
    
    @field_validator("bot_token")
    @classmethod
    def validate_bot_token(cls, v):
        if not v or ":" not in v:
            raise ValueError("BOT_TKORN must be i na format 'numbers:letters'")
        return v

class ClientSettings(BaseModel):
    login: str
    password: str
    database_url: str
    debug_mode: bool

class ConfigSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
        env_nested_delimiter="__",
        case_sensitive = False)
    bs: BotSettings
    cs: ClientSettings

s = ConfigSettings()
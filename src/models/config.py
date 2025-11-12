from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr


class AppConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=("/Users/daniko/Documents/Code/Python/PanOS-Backup/src/.env"),
        env_file_encoding="utf-8",
    )
    HOST: str
    API_KEY: SecretStr
    BACKUP_PATH: str
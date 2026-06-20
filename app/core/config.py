from pathlib import Path
from pydantic_settings import BaseSettings,SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / ".env"

class Settings(BaseSettings):

    MISTRAL_API_KEY: str
    MISTRAL_MODEL : str

    MYSQL_HOST: str
    MYSQL_PORT: int
    MYSQL_USER: str
    MYSQL_PASSWORD: str
    MYSQL_DATABASE: str

    JWT_SECRET_KEY: str
    ALGORITHM : str
    TOKEN_TIMEOUT : int

    LOG_LEVEL: str

    CHROMA_DB_PATH: str

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8"
    )


settings = Settings()
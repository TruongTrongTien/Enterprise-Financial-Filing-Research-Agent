from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Search for a .env file starting from the backend package and walking up to the
# project root. This lets `uvicorn app.main:app` work whether it is launched
# from the repo root or from the `backend/` directory.
_HERE = Path(__file__).resolve()
_ENV_CANDIDATES = [
    Path.cwd() / ".env",
    _HERE.parents[2] / ".env",  # backend/.env
    _HERE.parents[3] / ".env",  # project root .env
]
_ENV_FILES = tuple(str(path) for path in _ENV_CANDIDATES if path.exists())


class Settings(BaseSettings):
    app_env: str = "local"
    database_url: str = "sqlite+pysqlite:///./app.db"
    cors_allowed_origins: str = "http://localhost:3000,http://127.0.0.1:3000"
    azure_openai_endpoint: str = ""
    azure_openai_api_key: str = ""
    azure_openai_api_version: str = ""
    azure_openai_chat_deployment: str = ""
    azure_openai_embedding_deployment: str = ""
    agent_planner_provider: str = "azure_openai"

    model_config = SettingsConfigDict(env_file=_ENV_FILES, extra="ignore")

    @property
    def cors_allowed_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_allowed_origins.split(",") if origin.strip()]


settings = Settings()

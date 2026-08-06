from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "ViroAssist"
    APP_VERSION: str = "1.0.0"

    API_PREFIX: str = "/api/v1"

    LOG_LEVEL: str = "INFO"

    GOOGLE_API_KEY: str = ""
    GROQ_API_KEY: str = ""

    CHROMA_DB_PATH: str = "./knowledge/embeddings"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True
    )


settings = Settings()

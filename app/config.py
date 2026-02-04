from pydantic_settings import BaseSettings
from pydantic import ConfigDict

class Settings(BaseSettings):
    openai_api_key: str
    openai_model: str = "gpt-4o-mini"

    model_config = ConfigDict(
        env_file=".env",
        extra="allow"
    )

settings = Settings()
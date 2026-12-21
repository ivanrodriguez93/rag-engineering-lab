from pydantic_settings import BaseSettings, SettingsConfigDict
from app.core.ollama.config import OllamaSettings

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_nested_delimiter='__', 
        env_nested_max_split=1, 
        env_file=".env"
    )
    ollama: OllamaSettings
    
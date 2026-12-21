from pydantic import BaseModel, HttpUrl, PositiveFloat
from pydantic_settings import BaseSettings, SettingsConfigDict

class OllamaSettings(BaseModel):
    model_name: str
    base_url: HttpUrl
    timeout: PositiveFloat = 60.0

# class Database(BaseModel):
#     host: str
#     port: int
#     name: str

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_nested_delimiter='__', 
        env_nested_max_split=1, 
        env_file=".env"
    )
    ollama: OllamaSettings
    # database: Database
    
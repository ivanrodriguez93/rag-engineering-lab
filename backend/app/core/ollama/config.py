from pydantic import BaseModel, HttpUrl, PositiveFloat

class OllamaSettings(BaseModel):
    model_name: str
    base_url: HttpUrl
    timeout: PositiveFloat = 60.0
from pydantic import BaseModel, PositiveInt, NonNegativeInt

class FixedSizeChunkerSettings(BaseModel):
    chunk_size: PositiveInt = 500
    overlap: NonNegativeInt = 0
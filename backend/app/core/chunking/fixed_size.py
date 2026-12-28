from dataclasses import dataclass
from app.core.document_readers.plain_text import TextDocument
from app.core.chunking.config import FixedSizeChunkerSettings

@dataclass
class Chunk:
    source_document: TextDocument
    content: str
    index: int = 0

class FixedSizeChunker:
    def __init__(self, settings: FixedSizeChunkerSettings):
        self.chunk_size = settings.chunk_size
        self.overlap = settings.overlap

    def generate_chunks(self, document: TextDocument) -> list[Chunk]:
        chunks = []

        for index, current_position in enumerate(range(0, len(document.content), self.chunk_size)):
            new_chunk = Chunk(
                source_document = document, 
                content = document.content[current_position : current_position + self.chunk_size], 
                index = index
            )
            chunks.append(new_chunk)
        
        return chunks
from dataclasses import dataclass
from app.core.document_readers.plain_text import DocumentContent
from app.core.chunking.config import FixedSizeChunkerSettings

@dataclass
class Chunk:
    document: DocumentContent
    content: str
    index: int = 0

class FixedSizeChunker:
    def __init__(self, settings: FixedSizeChunkerSettings):
        self.chunk_size = settings.chunk_size
        self.overlap = settings.overlap

    def generate_chunks(self, document_content: DocumentContent) -> list[Chunk]:
        chunks = []

        for index, current_position in enumerate(range(0, len(document_content.content), self.chunk_size)):
            new_chunk = Chunk(
                document = document_content, 
                content = document_content.content[current_position : current_position + self.chunk_size], 
                index = index
            )
            chunks.append(new_chunk)
        
        return chunks
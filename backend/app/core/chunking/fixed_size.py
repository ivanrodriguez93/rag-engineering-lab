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
        text = document.content
        cut_interval = self.chunk_size - self.overlap
        chunks = []

        for index, start in enumerate(range(0, len(text), cut_interval)):
            end = start + self.chunk_size
            chunks.append(
                Chunk(
                    source_document=document,
                    content=text[start:end],
                    index=index,
                )
            )

            if end >= len(text):
                break

        return chunks
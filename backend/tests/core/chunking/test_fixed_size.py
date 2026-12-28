from app.core.chunking.config import FixedSizeChunkerSettings
from app.core.chunking.fixed_size import FixedSizeChunker
from app.core.document_readers.plain_text import TextDocument


def test_generates_chunks_without_overlap():
    document = TextDocument(file_name="notes.txt", content="ABCDEFGHIJ")
    settings = FixedSizeChunkerSettings(chunk_size=4, overlap=0)
    chunker = FixedSizeChunker(settings)
    expected_contents = ["ABCD", "EFGH", "IJ"]

    chunks = chunker.generate_chunks(document)

    assert len(chunks) == len(expected_contents)
    for index, chunk in enumerate(chunks):
        assert chunk.content == expected_contents[index]
        assert chunk.index == index
        assert chunk.source_document is document

def test_generates_chunks_with_overlap():
    document = TextDocument(file_name="notes.txt", content="ABCDEFGHIJ")
    settings = FixedSizeChunkerSettings(chunk_size=4, overlap=1)
    chunker = FixedSizeChunker(settings)

    chunks = chunker.generate_chunks(document)

    assert [chunk.content for chunk in chunks] == ["ABCD", "DEFG", "GHIJ"]
    assert [chunk.index for chunk in chunks] == [0, 1, 2]
    assert all(chunk.source_document is document for chunk in chunks)
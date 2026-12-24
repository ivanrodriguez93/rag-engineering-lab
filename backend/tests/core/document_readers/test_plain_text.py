from pathlib import Path

from app.core.document_readers.plain_text import PlainTextDocumentReader

CONTENT = """El café está listo.
Mañana habrá más pruebas."""
NAME ="notes.txt"


def test_reads_utf8_document(tmp_path: Path):
    file_path = tmp_path / NAME
    file_path.write_text(CONTENT, encoding="utf-8")

    document_reader = PlainTextDocumentReader()
    data = document_reader.read(file_path)
    
    assert data.content == CONTENT
    assert data.file_name == NAME
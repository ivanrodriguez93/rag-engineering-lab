from pathlib import Path
import pytest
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


def test_missing_file_raises_file_not_found_error(tmp_path: Path):
    file_path = tmp_path / NAME
    # No creamos el archivo para este el test

    document_reader = PlainTextDocumentReader()
    
    with pytest.raises(FileNotFoundError):
        document_reader.read(file_path)


# parametrize -> Run this test twice: once with an empty file and once with a file containing only whitespace.
@pytest.mark.parametrize("content", ["", " \t\n"])
def test_rejects_empty_document(tmp_path: Path, content):
    file_path = tmp_path / NAME
    file_path.write_text(content, encoding="utf-8")

    document_reader = PlainTextDocumentReader()
    
    with pytest.raises(ValueError):
        document_reader.read(file_path)


def test_rejects_invalid_utf8(tmp_path: Path):
    file_path = tmp_path / NAME
    file_path.write_bytes(b"\xff") # Escribo un byte que no es utf-8

    document_reader = PlainTextDocumentReader()
    
    with pytest.raises(UnicodeDecodeError):
        document_reader.read(file_path)
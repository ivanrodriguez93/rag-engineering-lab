
from dataclasses import dataclass
from pathlib import Path


@dataclass 
class DocumentContent:
    file_name: str
    content: str


class PlainTextDocumentReader:

    def read(self, path: Path, encoding="utf-8") -> DocumentContent:
        with open(path, "r", encoding=encoding) as file:
            content = file.read()
            if (len(content.strip()) == 0):
                raise ValueError("Document has no text content.")

        return DocumentContent(file_name=path.name, content=content)

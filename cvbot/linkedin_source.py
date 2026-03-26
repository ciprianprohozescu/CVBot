from __future__ import annotations

from pathlib import Path

from cvbot.io_utils import read_pdf_file, read_text_file


def read_linkedin_content(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return read_pdf_file(path)
    return read_text_file(path)


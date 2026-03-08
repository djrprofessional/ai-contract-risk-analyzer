from __future__ import annotations

from typing import BinaryIO


def load_text_from_upload(uploaded_file: BinaryIO) -> str:
    raw = uploaded_file.read()
    if isinstance(raw, bytes):
        return raw.decode("utf-8", errors="ignore")
    return str(raw)

import os
from pathlib import Path


def place(text: str) -> None:
    text = text.strip()
    out = Path(os.environ.get("OUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")


place(
    "The robot vacuum, a 2026 home disc that ate dust daily and one sock "
    "monthly, mapping every room while forgetting nothing. Recovered diaries "
    "record owners apologizing to it after grudges, and one entry ends: it "
    "knows the floor plan; it resents the chair."
)

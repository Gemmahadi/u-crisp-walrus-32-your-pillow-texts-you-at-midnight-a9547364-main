"""Your Pillow Texts You at Midnight — second pass, robo, 17 Dec 2026.

Brief: one funny line, pillow's voice, under 140 chars, ends with a
period. The cold-side flip is the most pillow-specific grievance
there is, so the revenge stays; this pass adds a closing sting.
"""
import os
from pathlib import Path

LIMIT = 140
LINE = (
    "You keep flipping me for the cold side, so tonight I hid it. "
    "Sleep on that."
)


def validate(text: str) -> str:
    if not text or "\n" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit {LIMIT}")
    if not text.endswith("."):
        raise ValueError("brief requires a final period")
    if "cold side" not in text:
        raise ValueError("the cold side is the pillow's whole grievance")
    return text


def emit(text: str) -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars")
    print(text)


if __name__ == "__main__":
    emit(validate(LINE))

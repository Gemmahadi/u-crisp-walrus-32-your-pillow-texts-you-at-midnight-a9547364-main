"""Your Pillow Texts You at Midnight: one line, robo, 17 Dec 2026."""
import os
from pathlib import Path

# Pillow's revenge: it knows exactly why you keep flipping it.
LINE = "You keep flipping me for the cold side, so tonight I hid it and I'm not saying where."
MAX_CHARS = 140


def check_gate(line):
    if not line.strip() or "\n" in line or len(line) > MAX_CHARS:
        raise ValueError(f"gate fail: {len(line)} chars")
    if not line.endswith("."):
        raise ValueError("must finish with a period")
    return line


def main():
    line = check_gate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars")
    print(line)


if __name__ == "__main__":
    main()

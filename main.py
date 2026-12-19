"""One-line funniest excuse for being late to work (late-to-work v2)."""

import os
import re
from pathlib import Path

LINE = "My barber sneezed mid-fade, so I spent forty minutes accepting a new forehead."
URL_PATTERN = re.compile(r"(?:https?://|www\.)", re.IGNORECASE)
MAX_CHARS = 140
MIN_WORDS = 12
MAX_WORDS = 14


def validate_line(text: str) -> str:
    if not text:
        raise ValueError("Line must not be empty.")
    if text != text.strip():
        raise ValueError("Line must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Line must be a single line.")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("Line must not contain control characters.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Line exceeds {MAX_CHARS} characters ({len(text)}).")
    if URL_PATTERN.search(text):
        raise ValueError("Line must not contain a URL.")
    word_count = len(text.split())
    if not (MIN_WORDS <= word_count <= MAX_WORDS):
        raise ValueError(f"Line must have {MIN_WORDS}-{MAX_WORDS} words ({word_count}).")
    return text


def write_output(text: str) -> Path:
    output_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = Path(output_env if output_env else "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(text + "\n", encoding="utf-8", newline="\n")
    return out_file


def main() -> None:
    text = validate_line(LINE)
    write_output(text)
    print(text)


if __name__ == "__main__":
    main()

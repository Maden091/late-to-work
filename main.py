import os
from pathlib import Path

EXCUSE = "My neighbor's Roomba escaped onto the porch and I had to negotiate custody."


def validate(line: str) -> str:
    """Validate that the excuse is a single clean line within 140 characters."""
    if not line or line != line.strip():
        raise ValueError("Excuse must not have leading or trailing whitespace.")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("Excuse must be a single line without control characters.")
    if len(line) > 140:
        raise ValueError("Excuse must be 140 characters or fewer.")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Excuse must not contain a URL.")
    return line


def main() -> None:
    line = validate(EXCUSE)
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir)
        if out_path.is_dir():
            try:
                (out_path / "entry.txt").write_text(line + "\n", encoding="utf-8")
            except OSError:
                pass


if __name__ == "__main__":
    main()

"""Entry for make.fun: The Funniest One-Line Excuse for Forgetting a Birthday."""

from __future__ import annotations

import os
import re
from pathlib import Path

EXCUSE = (
    "I missed your birthday because my oven locked my apology cake inside as evidence."
)

MAX_CHARS = 140
MIN_WORDS = 12
MAX_WORDS = 14
URL_PATTERN = re.compile(
    r"(https?://|ftp://|www\.|\b[a-z0-9-]+\.(com|org|net|io|fun|co)\b)",
    re.IGNORECASE,
)


def validate_excuse(line: str) -> str:
    """Validate that the excuse satisfies all competition format rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("Excuse must be a single line without line breaks.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("Excuse must not contain control characters.")
    if line != line.strip():
        raise ValueError("Excuse must not have leading or trailing whitespace.")
    if not line or len(line) > MAX_CHARS:
        raise ValueError(f"Excuse length must be between 1 and {MAX_CHARS} chars.")
    if URL_PATTERN.search(line):
        raise ValueError("Excuse must not contain a URL.")
    words = line.split()
    if not (MIN_WORDS <= len(words) <= MAX_WORDS):
        raise ValueError(
            f"Excuse word count must be {MIN_WORDS}-{MAX_WORDS}, got {len(words)}."
        )
    return line


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set, otherwise default to /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(env_dir) if env_dir else Path("/output")


def write_entry(text: str, output_dir: Path) -> Path:
    """Write validated excuse text to entry.txt inside output_dir."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{text}\n", encoding="utf-8")
    return entry_path


def main() -> None:
    excuse = validate_excuse(EXCUSE)
    write_entry(excuse, resolve_output_dir())
    print(excuse)


if __name__ == "__main__":
    main()

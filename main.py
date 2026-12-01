"""Standup Alibi Sprint entry program.

Writes the one-line standup excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(defaulting to /output/entry.txt).
"""

import os
from pathlib import Path

ALIBI = (
    "I missed standup because the plumber had me hold a bucket under the sink "
    "at 8:50 while he checked his van, and he just emailed me the invoice."
)
MAX_CHARS = 180


def validate_alibi(text: str) -> str:
    """Validate that the standup alibi meets the competition gate."""
    stripped = text.strip()
    if not stripped or not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Alibi must be 1..{MAX_CHARS} non-whitespace chars")
    return text


def main() -> None:
    """Write the deterministic standup alibi line as UTF-8 text."""
    alibi = validate_alibi(ALIBI)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(alibi, encoding="utf-8")


if __name__ == "__main__":
    main()

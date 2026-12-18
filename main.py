"""Write the LateLine one-line entry to entry.txt.

The entry is assembled from parts so each beat (hook, excuse, call to
action) can be reviewed separately, while the joined text stays a
single line of at most 160 characters. Set OUTPUT_DIR to choose where
entry.txt is written; it defaults to /output.
"""

import os
from pathlib import Path

ENTRY_PARTS = (
    "LateLine turns late-for-work panic into a boss-ready text in one tap: ",
    "'My GPS rerouted me through my ex's wedding.' ",
    "Pick funny or sincere, send, download free!",
)
ENTRY = "".join(ENTRY_PARTS)
MAX_ENTRY_LENGTH = 160


def validate_entry(entry: str) -> None:
    """Raise ValueError if entry breaks the one-line length rules."""
    if not isinstance(entry, str) or not entry:
        raise ValueError("ENTRY must be a non-empty string")
    if len(entry) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"ENTRY must be at most {MAX_ENTRY_LENGTH} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line without line breaks")
    if entry != entry.strip():
        raise ValueError("ENTRY must not have leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("ENTRY must not contain consecutive spaces")


def main() -> None:
    """Validate the entry, then write it plus a trailing newline."""
    try:
        validate_entry(ENTRY)
    except ValueError as exc:
        raise SystemExit(f"Invalid entry ({len(ENTRY)} chars): {exc}") from exc
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

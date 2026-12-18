import os
from pathlib import Path

ENTRY = "LateLine turns late-for-work panic into a boss-ready text in one tap: 'My GPS rerouted me through my ex's wedding.' Pick funny or sincere, send, download free!"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"ENTRY must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

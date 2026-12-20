#!/usr/bin/env python3
"""Write the alarm clock's fifth-snooze text to /output/entry.txt."""
from pathlib import Path

TEXT = (
    "7:45, snooze five: I've lied to your 9am, cancelled your 'early run,' "
    "and your duvet still isn't paying rent."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 139
    assert "\n" not in TEXT
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(TEXT + "\n", encoding="utf-8")
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Emit the popup line for this make.fun entry."""

import os
from pathlib import Path


POPUP_LINE = (
    "Restart required: this update only nudges the Settings icon, but I waited "
    "for your unsaved tax sheet, 40 tabs, and one perfect sentence. "
    "You have 10 minutes. [Restart now] [Lie about later]"
)
CHARACTER_CEILING = 199
# The comedy is in the confession: a trivial change, timed for maximum damage.


def check_length(line: str) -> None:
    if not line.strip():
        raise ValueError("the popup line must not be blank")
    if len(line) > CHARACTER_CEILING:
        raise ValueError(
            f"popup line is {len(line)} characters; ceiling is {CHARACTER_CEILING}"
        )


def deliver() -> Path:
    check_length(POPUP_LINE)
    destination_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / "entry.txt"
    target.write_text(POPUP_LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"wrote {len(POPUP_LINE)} characters to {written}")

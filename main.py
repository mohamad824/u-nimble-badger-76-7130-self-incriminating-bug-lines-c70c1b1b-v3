"""Emit one self-incriminating bug-report subject line."""

from pathlib import Path

LINE = (
    "App deleted my wedding photos after I tapped 'Delete wedding "
    "photos' twice to check whether it would really do it"
)
LIMIT = 200  # subject line must read in one breath
DESTINATION = Path("/output/entry.txt")


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")
    if len(LINE) > LIMIT:
        raise ValueError(f"entry line is {len(LINE)} chars; limit is {LIMIT}")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

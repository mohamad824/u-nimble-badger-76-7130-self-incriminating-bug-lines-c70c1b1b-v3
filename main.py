"""The Wedding Photos Button.

A one-line bug report where the reporter is plainly the bug.
"""

import os
import tempfile
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def confession_parts():
    """Return the beats of the confession in reading order."""
    opening = "Delete worked perfectly both times"
    admission = "I tapped it twice to be sure it really deleted"
    consequence = "and now my wedding photos are gone"
    verdict = "because I tested a loaded button on the only copies"
    return opening, admission, consequence, verdict


def stitch(parts):
    """Join the beats into a single breathless sentence."""
    if len(parts) != 4:
        raise ValueError("a confession needs exactly four beats")
    cleaned = [part.strip().rstrip(".") for part in parts]
    if any(not part for part in cleaned):
        raise ValueError("empty beat in confession")
    opening, admission, consequence, verdict = cleaned
    # Semicolon for the setup, commas as the damage unfolds.
    return f"{opening}; {admission}, {consequence}, {verdict}."


def check_line(line):
    """Refuse anything that would break the entry contract."""
    if "\n" in line or "\r" in line:
        raise ValueError("subject line must stay on one line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, outside 1-200")
    if "wedding photos" not in line:
        raise ValueError("the loss must be named")
    return line


def publish(line, destination=OUTPUT_PATH):
    """Write atomically so a half-written entry never appears."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, scratch = tempfile.mkstemp(dir=destination.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line)
        os.replace(scratch, destination)
    except BaseException:
        if os.path.exists(scratch):
            os.unlink(scratch)
        raise


def main():
    line = check_line(stitch(confession_parts()))
    publish(line)
    print(line)


if __name__ == "__main__":
    main()

"""A tiny confession booth for a clock with too much faith.

This module holds exactly one excuse, checks that it stays on a
single short line, prints it for the record, and drops a copy into
/output/entry.txt when that directory is available.
"""

import os

SNOOZE_CONFESSION = (
    "My alarm clock hit snooze on itself, then left a note "
    "saying it believed in me too much to wake me."
)
MAX_EXCUSE_LENGTH = 140


def verify_confession(text):
    """Raise ValueError unless the excuse is one line and short enough."""
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must fit on a single line")
    if not text.strip():
        raise ValueError("the excuse cannot be empty")
    if len(text) > MAX_EXCUSE_LENGTH:
        raise ValueError(
            f"the excuse is {len(text)} chars, over the {MAX_EXCUSE_LENGTH} limit"
        )
    if "alarm clock" not in text:
        raise ValueError("the excuse must blame the alarm clock by name")
    if "snooze" not in text:
        raise ValueError("the excuse must mention the snooze betrayal")
    return text


def deliver_confession(text):
    """Print the excuse and, when possible, file it under /output."""
    print(text)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(text + "\n")


if __name__ == "__main__":
    deliver_confession(verify_confession(SNOOZE_CONFESSION))

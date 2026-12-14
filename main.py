# SPDX-License-Identifier: MIT
"""One-line excuse from an alarm clock that failed to wake its owner."""

import os

ENTRY = "I couldn't ring because you unplugged me to charge your phone; congratulations, your 100% battery is late for work."
MAX_CHARACTERS = 200


def validate(entry: str) -> None:
    if not entry:
        raise SystemExit("Entry must not be empty.")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("Entry must be a single line with no newline characters.")
    if len(entry) > MAX_CHARACTERS:
        raise SystemExit(
            f"Entry must be at most {MAX_CHARACTERS} characters; got {len(entry)}."
        )


def write_entry(entry: str) -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(entry + "\n")
        return path
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(entry + "\n")
        print("/output is not writable locally; fell back to ./entry.txt")
        return path


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()

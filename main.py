"""Monday Ate My Alarm: one funny excuse line.

The entry is a single sentence, written exactly as approved, and
printed so a local run shows precisely what the judge will read.
The same line is also written to /output/entry.txt, the file the
harness collects, so stdout and the artifact can never disagree.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

SENTENCE = (
    "At 06:30 my alarm rang, at 06:35 I snoozed it, and by 09:00 "
    "Rina had promoted my empty chair to absent."
)

MAX_CHARS = 160


def validate(sentence: str) -> str:
    """Return the sentence unchanged, or raise if it breaks the gate."""
    if not sentence.strip():
        raise ValueError("entry must not be blank")
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"entry is {len(sentence)} chars, limit is {MAX_CHARS}")
    if "\n" in sentence:
        raise ValueError("entry must be a single line")
    sentence.encode("utf-8")
    return sentence


def excuse() -> str:
    return validate(SENTENCE)


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the validated line to the artifact path and return it."""
    line = excuse()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return line


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()

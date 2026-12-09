"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech, with at most one sentence of context
before it, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line: a parent snaps at a parent-teacher meeting, blurting out blame
before thinking. The quoted speech is exactly four words.
"""

import os

TEXT = 'During the parent meeting, I snapped, "Your kid started it."'


def validate(text: str) -> None:
    """Enforce the bounty caps: at most 140 characters, and the quoted
    speech must be exactly four words."""
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    start = text.index('"')
    end = text.rindex('"')
    if start == end:
        raise ValueError("entry must contain one quoted line of speech")
    spoken = text[start + 1:end].strip().rstrip(".")
    words = spoken.split()
    if len(words) != 4:
        raise ValueError(f"quoted speech must be exactly 4 words, got {len(words)}: {words!r}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

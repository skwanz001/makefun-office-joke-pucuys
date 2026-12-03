"""One-Line Office Joke Laugh-Off entry.

Writes a single one-line joke about office life to /output/entry.txt.
Standard library only: the grading sandbox installs nothing.
"""

import os
from pathlib import Path

JOKE = "My performance review said I need to be 'more visible', so I started replying-all to everything."


def main() -> None:
    text = JOKE.strip()
    # Same gate as the sealed scorer: UTF-8 text, 1-200 chars, one line.
    if not 1 <= len(text) <= 200:
        raise ValueError(f"joke must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

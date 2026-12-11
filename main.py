"""Write the one-line excuse entry, checking it against the gate first."""

import os
import re

# The confession stacks three exact differences (stale cache, skewed
# clock, the untested double click) plus who was watching, and when.
LINE = (
    "It works on my machine, where the prices were yesterday's cache, "
    "the clock was three hours behind prod, and I never dared click Pay "
    "twice with the CEO watching at 9:04am."
)


def check(text: str) -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    # Task: one line, one sentence (count sentence-ending punctuation
    # only when followed by whitespace or end of text).
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(re.findall(r"[.!?](?:\s|$)", text)) != 1:
        raise ValueError("entry must be a single sentence")
    text.encode("utf-8")


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    check(written)
    if written != LINE:
        raise ValueError("written entry does not match the intended line")
    print(f"wrote {len(written)} characters to {path}")


if __name__ == "__main__":
    main()

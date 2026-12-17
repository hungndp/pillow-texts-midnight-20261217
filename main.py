"""Your Pillow Texts You at Midnight.

Emits the pillow's midnight text as entry.txt.
"""

import os

TEXT = (
    "Marco hid his 5:30 alarm under your pillow, so at midnight I'm "
    "sliding it back — tomorrow he wakes hugging your drool side."
)

# Gate from the kit: 1-140 UTF-8 characters, and the brief wants the
# line to finish with a period.
CHAR_LIMIT = 140
REQUIRED_ENDING = "."


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"{len(text)} chars is outside 1-{CHAR_LIMIT}")
    if not text.strip():
        raise ValueError("text is only white space")
    if not text.endswith(REQUIRED_ENDING):
        raise ValueError("text must end with a period")
    if "\n" in text:
        raise ValueError("text must stay on one line")


def entry_file() -> str:
    """Resolve entry.txt under $MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> None:
    check_gate(TEXT)
    target = entry_file()
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    # Read it back: the judged bytes must match the gated text exactly.
    with open(target, encoding="utf-8") as fh:
        on_disk = fh.read()
    if on_disk != TEXT:
        raise RuntimeError(f"readback mismatch in {target}: {on_disk!r}")
    check_gate(on_disk)
    print(f"wrote {target} ({len(on_disk)}/{CHAR_LIMIT} chars, ends with period)")


if __name__ == "__main__":
    main()

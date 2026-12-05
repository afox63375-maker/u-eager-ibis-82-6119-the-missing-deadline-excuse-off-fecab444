"""The Missing Deadline Excuse-Off entry.

Writes one sentence -- the funniest excuse an AI coding agent could give
for missing a deadline -- to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. The program writes the text, reads it back, and
verifies every gate rule before reporting success.
"""

import os
import sys

EXCUSE = (
    "Sorry, I hit the token limit mid-sentence, so I outsourced the "
    "deadline to a future version of me that does not exist yet."
)


def self_check(text: str, raw: bytes) -> list[str]:
    """Verify the written text against every gate rule. Returns failures."""
    failures: list[str] = []
    if not text:
        failures.append("empty output")
    if not text.strip():
        failures.append("whitespace-only output")
    if text != text.strip():
        failures.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        failures.append("contains a newline")
    if raw.endswith(b"\n") or raw.endswith(b"\r"):
        failures.append("trailing newline in file")
    if "  " in text:
        failures.append("double space inside the sentence")
    for mark in ("!", "?", ";", ":"):
        if mark in text:
            failures.append(f"extra sentence terminator {mark!r} present")
    if len(text) < 1 or len(text) > 200:
        failures.append(f"length {len(text)} chars outside 1-200")
    words = text.split()
    if len(words) > 30:
        failures.append(f"{len(words)} words, over the 30-word limit")
    if text.count(".") != 1 or not text.endswith("."):
        failures.append("not exactly one sentence (one terminal period)")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not pure ASCII")
    if raw != text.encode("utf-8"):
        failures.append("file bytes are not the UTF-8 encoding of the text")
    return failures


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)

    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")

    failures = self_check(text, raw)
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1

    words = len(text.split())
    print(
        f"OK: wrote {path} ({len(text)} chars, {len(raw)} bytes, "
        f"{words} words, 1 sentence)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

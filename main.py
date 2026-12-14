#!/usr/bin/env python3
"""One line to your boss you'd never send.

Writes the single entry line to entry.txt inside the output directory
($MAKEFUN_OUTPUT_DIR, else /output, else <script_dir>/output), then
verifies the written file round-trips back to the exact same line.
Exit 0 on success, 1 on any validation failure.
"""

import os
import re
import sys
from pathlib import Path

# The entry: one line, specific numbers doing the punchline work.
# Revision after first run: v1 ended on a plain comparison ("longer than
# the meeting we skipped"), which completes the thought instead of
# reversing it. v2 quotes the boss's own "quick 2-minute call", anchors
# the 30-minute meeting it replaced, and lands the twist in the last
# five words as deadpan arithmetic: 47 - 30 = 17 extra.
LINE = (
    "Your 'quick 2-minute call' hit 47 minutes, so I did the maths: "
    "it replaced the 30-minute meeting and billed us 17 extra."
)

MIN_LEN = 95
MAX_LEN = 150

FILLER_LAST_WORDS = {
    "please", "thanks", "today", "now", "soon", "etc", "stuff",
    "thing", "things", "really", "very", "just", "ok", "okay",
}

CLICHE_PHRASES = (
    "per my last email",
    "final_v9",
    "ping",
    "2am",
    "2 a.m",
    "stole my idea",
    "my idea",
    "time management",
    "overtime",
    "lembur",
    "asap",
    "synergy",
    "circle back",
    "touch base",
)


def validate(line: str) -> list[str]:
    errors: list[str] = []

    if "\n" in line or "\r" in line:
        errors.append("line must be a single line")
    if line != line.strip() or not line:
        errors.append("line must be non-empty without leading/trailing space")
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        errors.append(f"length {len(line)} outside {MIN_LEN}-{MAX_LEN} chars")
    if any(ord(ch) > 127 for ch in line):
        errors.append("line must be ASCII only")

    numbers = re.findall(r"\d+", line)
    if len(set(numbers)) < 2:
        errors.append(f"need >=2 distinct specific numbers, found {numbers}")

    words = re.findall(r"[A-Za-z']+", line)
    if not words:
        errors.append("line has no words")
    elif words[-1].lower() in FILLER_LAST_WORDS:
        errors.append(f"last word '{words[-1]}' is filler, punchline must land last")

    lowered = line.lower()
    for phrase in CLICHE_PHRASES:
        if phrase in lowered:
            errors.append(f"cliche phrase present: {phrase!r}")

    if not line.endswith("."):
        errors.append("line should end with a full stop for deadpan delivery")

    # The twist must land late: a number has to sit inside the last
    # five words so the punchline is carried by the ending, not the setup.
    tokens = line.rstrip(".").split()
    if not any(any(ch.isdigit() for ch in tok) for tok in tokens[-5:]):
        errors.append("no number in last 5 words; punchline must land at the end")

    # Arithmetic honesty: when the line claims an overage, it must add up.
    hit = re.search(r"hit (\d+) minutes", line)
    meeting = re.search(r"(\d+)-minute meeting", line)
    extra = re.search(r"(\d+) extra", line)
    if hit and meeting and extra:
        expected = int(hit.group(1)) - int(meeting.group(1))
        if int(extra.group(1)) != expected:
            errors.append(
                f"overage maths wrong: {hit.group(1)}-{meeting.group(1)} "
                f"is {expected}, not {extra.group(1)}"
            )

    return errors


def output_dir(script_dir: Path) -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output
    return script_dir / "output"


def main() -> int:
    errors = validate(LINE)
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    script_dir = Path(__file__).resolve().parent
    out_dir = output_dir(script_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"

    # Fresh file each run: remove any previous output first.
    if out_file.exists():
        out_file.unlink()
    out_file.write_text(LINE + "\n", encoding="ascii")
    os.chmod(out_file, 0o644)

    # Round-trip check: what landed on disk must equal the entry line.
    written = out_file.read_text(encoding="ascii")
    if written != LINE + "\n":
        print("FAIL: round-trip mismatch on written entry.txt", file=sys.stderr)
        return 1

    # Committed entry.txt (repo root) must match when present.
    committed = script_dir / "entry.txt"
    if committed.is_file():
        committed_text = committed.read_text(encoding="ascii")
        if committed_text != LINE + "\n":
            print("FAIL: committed entry.txt differs from generated line", file=sys.stderr)
            return 1
        print("committed entry.txt: match")
    else:
        print("committed entry.txt: not present yet (first build)")

    numbers = sorted(set(re.findall(r"\d+", LINE)), key=int)
    print(f"line: {LINE}")
    print(f"length: {len(LINE)} chars")
    print(f"distinct numbers: {numbers}")
    print(f"wrote: {out_file} (mode 0644)")
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())

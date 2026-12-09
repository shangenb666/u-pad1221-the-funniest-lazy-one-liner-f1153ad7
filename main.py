"""Lazy one-liner: outsourcing a two-word text to a named flatmate,
Priya, from the next sofa cushion turns ordinary sloth into a measured
14:03 micro-scene, and the commute comparison prices the tiny reach."""

import os
import sys
from pathlib import Path

ENTRY = (
    "At 14:03 I asked my flatmate Priya to text me 'get up' from the sofa "
    "arm, because the remote was on my stomach and reaching my water felt "
    "like a commute, and Priya just replied 'no'."
)
MAX_CHARS = 200  # bounty cap: one line, at most 200 characters


def validate(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

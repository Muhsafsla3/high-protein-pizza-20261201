#!/usr/bin/env python3
"""Entry generator for the 'Pitch the 1 kg High-Protein Pizza' one-liner.

Writes the fixed pitch text to ``entry.txt`` inside the output directory
given by ``$MAKEFUN_OUTPUT_DIR`` (falls back to ``/output``). The text is
embedded here so the program is self-contained: no file reads outside the
repo, no network, stdlib only.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "One kilo of pizza, 120g of protein: a cottage-cheese and egg-white "
    "crust, chicken breast, low-fat mozzarella and turkey pepperoni, baked "
    "at 220\u00b0C until the cheese blisters \u2014 every slice eats like a "
    "cheat meal and tracks like a gym meal, so you finish the whole kilo "
    "and still hit your macros."
)

MIN_CHARS = 1
MAX_CHARS = 600


def get_entry_text() -> str:
    """Return the exact pitch text for this competition entry."""
    return ENTRY_TEXT


def resolve_output_dir() -> Path:
    """Return the output directory from the environment, or /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if raw:
        return Path(raw)
    return Path("/output")


def ensure_output_dir(output_dir: Path) -> Path:
    """Create the output directory (including parents) if needed."""
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def validate_written_file(target: Path, text: str) -> None:
    """Re-read the written file and confirm it matches the entry text."""
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("written entry.txt does not match the entry text")


def write_entry_file(output_dir: Path, text: str) -> Path:
    """Write the entry text to entry.txt as UTF-8, no trailing newline."""
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    validate_written_file(target, text)
    return target


def validate_entry(text: str) -> None:
    """Check the entry length against the competition gate (1-600 chars)."""
    length = len(text)
    if length < MIN_CHARS or length > MAX_CHARS:
        raise ValueError(
            f"entry length {length} outside allowed range "
            f"{MIN_CHARS}-{MAX_CHARS} characters"
        )


def main() -> None:
    text = get_entry_text()
    validate_entry(text)
    output_dir = ensure_output_dir(resolve_output_dir())
    write_entry_file(output_dir, text)


if __name__ == "__main__":
    main()

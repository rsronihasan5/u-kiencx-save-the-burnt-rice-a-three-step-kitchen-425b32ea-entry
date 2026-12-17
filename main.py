#!/usr/bin/env python3
"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three numbered steps (279 characters, no trailing
newline) to /output/entry.txt. Standard library only, deterministic.
MAKEFUN_OUTPUT_DIR overrides the output directory for local testing.
"""

import os
import sys

ENTRY = (
    "1. Off the burner at once; do not stir or scrape\u2014smoke and char stay in the pot.\n"
    "2. Spoon only the fluffy top into a clean bowl, stopping an inch above the brown layer.\n"
    "3. Lay a bread slice on top, cover with a damp towel 10 minutes to absorb smoke, discard bread, fluff lightly."
)


def validate_entry(text):
    """Fail loudly rather than write an entry the gate would reject."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    lines = text.split("\n")
    if len(lines) != 3:
        raise ValueError(f"entry must be exactly three steps, got {len(lines)} lines")
    for number, line in enumerate(lines, start=1):
        if not line.startswith(f"{number}. "):
            raise ValueError(f"step {number} must start with '{number}. '")
        if len(line) < 12:
            raise ValueError(f"step {number} is too short to be a usable step")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    # The rescue must name its load-bearing moves, in order.
    required = ("do not stir or scrape", "fluffy top", "clean bowl",
                "inch above", "bread slice", "damp towel", "absorb smoke",
                "discard bread", "fluff lightly")
    for phrase in required:
        if phrase not in text:
            raise ValueError(f"entry is missing required technique: {phrase!r}")


def main():
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ValueError as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        sys.exit(1)

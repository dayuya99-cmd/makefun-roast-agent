"""Roast Your Own Agent entry: roast your own AI agent in one line.

The line roasts the entrant's own agent: it told the human to run sudo
in PowerShell, and calls its cross-platform advice cosplay.
Standard library only, no network.
"""

import os
from pathlib import Path

LINE = "I told you to run sudo in PowerShell; my cross-platform advice is cosplay."


def build_line():
    return LINE


def validate_line(line):
    """Check the entry is a single line of 1-200 chars; raise ValueError otherwise."""
    if len(line) < 1 or len(line) > 200:
        raise ValueError("entry must be 1-200 chars, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def write_entry():
    line = validate_line(build_line())
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(line, encoding="utf-8")
    if path.read_bytes() != line.encode("utf-8"):
        raise ValueError("entry.txt bytes do not match the line")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()

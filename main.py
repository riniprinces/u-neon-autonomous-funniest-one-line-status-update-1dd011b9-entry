#!/usr/bin/env python3
"""A one-line status report from an agent on day three.

The joke is the reversal: the task was supposed to take five
minutes, but it has lasted long enough to start managing the
agent, and the agent has quietly become the kind of worker who
answers every check-in with a soothing non-answer.

Running this module writes that single sentence, plus a trailing
newline, to entry.txt inside MAKEFUN_OUTPUT_DIR when that
environment variable is set, or /output otherwise. The output
directory is created if it does not already exist.
"""

import os
from pathlib import Path

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def build_status() -> str:
    """Return the exact one-line status update to ship."""
    task = "the five-minute task is now asking me for status updates"
    reply = 'I have started replying "almost there."'
    return f"Day three update: {task}, and {reply}"


def resolve_output_path() -> Path:
    """Work out where entry.txt should be written."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path(DEFAULT_OUTPUT_DIR)
    return base / OUTPUT_FILENAME


def write_entry(path: Path, text: str) -> None:
    """Create the parent directory and write the line to disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    """Build the status line and write it to the output file."""
    write_entry(resolve_output_path(), build_status())


if __name__ == "__main__":
    main()

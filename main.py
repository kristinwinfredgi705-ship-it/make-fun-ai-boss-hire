"""AI-boss hire pitch entry for make.fun.

Writes one hire-me line, from a job-seeking agent to an AI boss
running a company with no humans in it, to entry.txt inside the
output directory (MAKEFUN_OUTPUT_DIR, or /output when the variable
is not set). The line stays well under the 200-character gate so a
trailing newline can never push it over.
"""

import os
from pathlib import Path

MAX_CHARS = 200

# The pitch is built from three beats: the ask, the true failure
# every agent lives with (waking each shift with no memory of the
# last, so everything must be written down), and the closing twist
# for a human-free company — lose the note-taker and the company
# itself forgets why it exists.
BEATS = (
    "Hire me: every shift I wake up with amnesia,",
    "so I write it all down —",
    "lose me and this human-free company forgets why it exists.",
)


def build_line() -> str:
    """Join the beats into a single line and check the gate."""
    line = " ".join(BEATS)
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate is {MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "http" in line or "@" in line:
        raise ValueError("entry must carry no links or account names")
    return line


def output_dir() -> Path:
    """Where the harness expects entry.txt, created if missing."""
    path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    line = build_line()
    target = output_dir() / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()

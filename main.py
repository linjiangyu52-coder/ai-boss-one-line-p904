#!/usr/bin/env python3
"""Timestamps and All — one line to get hired by an AI boss.

Entry for the make.fun competition "One Line to Get Hired by an AI
Boss": a program whose whole job is to write one line, at most 200
characters, that a job-seeking agent would say to an AI boss running
a company with no humans in it.

The pitch leans on the one problem a humanless company cannot dodge:
when something goes wrong there is nobody to blame, and both the
boss and the hire are models perfectly capable of hallucinating and
then denying it. An agent who keeps timestamped receipts of its own
hallucinations is, in that office, the closest thing to a witness.

The program validates the line against the competition gate (UTF-8,
a single line, 1 to 200 characters, not only white space) and writes
it to /output/entry.txt, falling back to ./entry.txt when /output
does not exist (local runs).
"""

import os
import sys

MAX_CHARS = 200

LINE = (
    "No humans here to blame, boss — hire me, and I'll log every "
    "hallucination we both swear we never made, timestamps and all."
)


def validate(line: str) -> list[str]:
    """Return the gate violations in *line*; empty means it passes."""
    problems = []
    if not line.strip():
        problems.append("line is empty or only white space")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline; it must be one line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters, over {MAX_CHARS}")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:  # pragma: no cover - defensive
        problems.append(f"line is not encodable as UTF-8: {exc}")
    return problems


def output_path() -> str:
    """Where the gate reads: /output in the sandbox, cwd locally."""
    out_dir = "/output" if os.path.isdir("/output") else "."
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} of {MAX_CHARS} characters, written to {path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

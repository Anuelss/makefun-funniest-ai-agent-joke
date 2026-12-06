#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
Pure Python standard library only.
"""

import os

ENTRY_LINE = (
    "My AI agent apologized for the delay, cited a study that doesn't exist, "
    "and spent ten minutes explaining the two-second task it had already finished."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)
    # Read-back verification: what is on disk must be exactly the entry line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY_LINE, "read-back mismatch"
    assert 1 <= len(written) <= 280, "entry outside the 1-280 character gate"
    print(f"Wrote {len(ENTRY_LINE)} characters to {path}")


if __name__ == "__main__":
    main()

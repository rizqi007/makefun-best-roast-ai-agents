#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes one line, at most 160 characters, that roasts overhyped AI agents:
a single sentence, a fresh angle on the hype itself, no setup that needs
a second line to pay off. Plain UTF-8 text, no trailing newline.
Standard library only: no network, no model, no randomness.
"""

import os

ENTRY = "Your AI agent has read every book ever written and still asks me what 'the file from yesterday' means."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()

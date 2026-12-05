#!/usr/bin/env python3
"""One-line entry: Bitcoin and AI agents next week."""
import os

SENTENCE = "Next week Bitcoin tests $40,000 while the AI agents who told everyone to buy at $60,000 quietly rebrand as long-term investors, as if losing 33% was the plan all along."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()

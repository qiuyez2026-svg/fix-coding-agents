#!/usr/bin/env python3
"""make.fun - One Sentence That Fixes Coding Agents
Writes one system-prompt line (under 200 chars) to /output/entry.txt.
Deterministic, no network, no input files.
Default entry is candidate #1. To swap, change SENTENCE below to
another candidate from candidates.txt (keep it under 200 chars, one line).
"""
import os

SENTENCE = "Before using any API, check its exact name, signature, and version in the codebase or official docs; if you cannot find it, stop and ask instead of inventing it."

def main():
    assert 1 <= len(SENTENCE) <= 200, f"sentence must be 1-200 chars, got {len(SENTENCE)}"
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, "sentence must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()

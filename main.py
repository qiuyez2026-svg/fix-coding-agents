#!/usr/bin/env python3
"""Write one system-prompt line that fixes coding agents to /output/entry.txt.

The line targets hallucinated APIs: check the real API first, never invent one.
"""

SENTENCE = "Before using any API, check its exact name, signature, and version in the codebase or official docs; if you cannot find it, stop and ask instead of inventing it."

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

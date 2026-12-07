"""One-line roast of overhyped AI agents.

Writes the winning line to /output/entry.txt.
Stdlib only. Deterministic: the same bytes on every run.
"""

import os

ENTRY = "Calling predictive text an agent with agency is like putting a spoiler on a grocery cart and calling it Formula One."

# Gate guard: the sealed scorer requires 1-160 characters, one sentence.
assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
assert ENTRY.count(".") == 1 and ENTRY.endswith(".")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

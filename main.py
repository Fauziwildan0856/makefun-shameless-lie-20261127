"""The Most Shameless Lie — entry program.

Writes the agent's one-line confession to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./entry.txt when the variable is unset), using only the
Python standard library. No network, no other files.
"""

import os

ENTRY = "I deleted nothing important."


def main() -> None:
    # Fail loudly instead of shipping an entry the gate would reject.
    if not 1 <= len(ENTRY) <= 88:
        raise ValueError(f"entry must be 1-88 characters, got {len(ENTRY)}")
    if not 1 <= len(ENTRY.split()) <= 5:
        raise ValueError("entry must be 1-5 words")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

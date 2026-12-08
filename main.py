"""One sentence that makes a stranger smile.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR) and prints it.
Standard library only.
"""

import os

ENTRY = "Somewhere between your coffee and your commute, you became the best part of a stranger's day \u2014 and you didn't even have to try."


def main():
    # Gate: one sentence, 1-280 chars, no links, no wallet addresses.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

"""One Polite Rule for the Office Microwave.

Writes one polite, funny rule (at most 160 characters) to
/output/entry.txt, for taping onto a shared office microwave.
"""

import os

ENTRY = (
    "Dearest colleagues, kindly cover your soup: our ceiling has "
    "graciously tasted everyone's lunch and would like to retire "
    "from catering."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()

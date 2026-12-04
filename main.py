"""Funniest Late Excuse: One Sentence, Judged.

Writes the winning excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
One sentence, 86 characters, inside the 1-199 gate. Deterministic: no
randomness, no network, no clock. The gate is checked at runtime so a
bad line fails loudly instead of submitting an invalid entry.
"""

import os

LINE = "Sorry I'm late, my toaster became self-aware at 8:47 and demanded a severance package."


def main():
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise ValueError("line outside the 1-199 character gate")
    if LINE.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

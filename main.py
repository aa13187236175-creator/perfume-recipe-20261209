#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry.

Writes one short DIY 'inspired by' recipe for Madam Moiselle perfume,
built from its public notes, to /output/entry.txt.
"""

import os

LINE = ("Inspired by Madam Moiselle: top — 6 orange, 4 mandarin, "
        "3 bergamot, 2 orange blossom; heart — 4 Turkish rose, "
        "3 jasmine, 2 ylang ylang, 1 mimosa; base — 3 patchouli, "
        "4 white musk, 1 vanilla, 1 vetiver in 30 ml alcohol. "
        "Macerate 4 weeks, shake it weekly, filter, patch-test first.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Lychee-Cap Mademoiselle: a 10 ml DIY perfume inspired by Coco Mademoiselle.

Original inspired-by blend from the public notes only. The fresh idea is
the late citrus cap: one drop of Sicilian orange is held back overnight
and added last, restoring the sparkle that alcohol dulls on day one.
"""

import os
from pathlib import Path

TEXT = """Lychee-Cap Mademoiselle (10 ml spray)
Need: 10 ml spray bottle, 9 ml perfumer's alcohol (or 190-proof vodka), droppers, oils below (fragrance oils fine for lychee, May rose, white musk).
1. Base: patchouli 2 drops, vetiver 1, vanilla 2, white musk 3.
2. Heart: May rose 3, jasmine 2, lychee 2.
3. Top: Sicilian orange 3, FCF bergamot 2 - hold back 1 orange drop.
4. Add alcohol, cap, shake 30 seconds. Rest overnight somewhere dark, then add the held orange drop and shake: this late citrus cap restores the sparkle alcohol dulls.
20 drops total (~10%): bright citrus over rose-jasmine-lychee, drying to clean patchouli-vetiver-vanilla musk. Wear 2 sprays next day. Patch-test first; flammable, avoid eyes and sun on sprayed skin."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = TEXT.strip()
    if not (1 <= len(text) <= 800):
        raise ValueError(f"entry is {len(text)} chars, must be 1-800")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    for note in ("orange", "bergamot", "rose", "jasmine", "lychee",
                 "patchouli", "vetiver", "vanilla", "musk"):
        if note not in text.lower():
            raise ValueError(f"missing public note: {note}")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

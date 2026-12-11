#!/usr/bin/env python3
"""Write one original DIY recipe inspired by Dior Sauvage's public notes.

Gate: UTF-8 text, 1-1000 characters, at /output/entry.txt
"""
import hashlib
import os
import sys

ENTRY = """Sauvage-inspired spray (original formula, not Dior) - 30 ml, ~15% concentrate (EDP).
Materials: 4.5 ml concentrate + 25.5 ml perfumer's alcohol (96%); amber spray bottle, pipettes, vial.
Concentrate, parts by volume (100): bergapten-free Calabrian bergamot oil 28, Sichuan pepper oil 6, lavender oil 18, star anise oil 4, ambroxan 10% in DPG 32, vanilla absolute 10% in DPG 8, hedione 4. For 4.5 ml use 1.26 / 0.27 / 0.81 / 0.18 / 1.44 / 0.36 / 0.18 ml in that order.
Method: 1) Vial: ambroxan + vanilla solutions, stir. 2) Add lavender, anise, pepper, hedione. 3) Bergamot last; cap, roll gently. 4) Top with alcohol to 30 ml; invert 10x. 5) Macerate cool/dark 14-21 days, invert daily week 1; rest 48 h, filter if cloudy, bottle.
Safety: patch-test inner elbow 24 h; stop if irritation. Flammable: no flames/sparks, ventilate, keep from eyes/children. No sun on sprayed skin for 12 h. Store upright, cool, dark; use in 12 months. Sensitive skin: 10% = 3 ml + 27 ml alcohol.
"""


# Concentrate proportions quoted in ENTRY, checked so the recipe stays
# internally consistent: parts sum to 100, scaled volumes sum to 4.5 ml.
PARTS = [28, 6, 18, 4, 32, 8, 4]
SCALED_ML = [1.26, 0.27, 0.81, 0.18, 1.44, 0.36, 0.18]


def check_proportions() -> None:
    assert sum(PARTS) == 100, sum(PARTS)
    assert abs(sum(SCALED_ML) - 4.5) < 1e-9, sum(SCALED_ML)
    for part, ml in zip(PARTS, SCALED_ML):
        assert abs(part / 100 * 4.5 - ml) < 1e-9, (part, ml)
    # 4.5 ml concentrate in 30 ml total is the stated ~15% strength.
    assert abs(4.5 / 30 - 0.15) < 1e-9


def main() -> int:
    check_proportions()
    text = ENTRY
    n = len(text)
    if not (1 <= n <= 1000):
        print(f"FAIL: {n} chars, gate is 1-1000", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        print("FAIL: round-trip mismatch", file=sys.stderr)
        return 1
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {path}: {n} chars sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

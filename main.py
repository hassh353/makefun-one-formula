#!/usr/bin/env python3
"""Write one reusable AI image formula that locks face, style and light.

Gate (program/v1): /output/entry.txt, UTF-8, 1-1000 characters.
Locally /output may not be writable, so fall back to ./output/entry.txt.
"""
import os

ENTRY = """SAME-FACE: paste F+S verbatim; change only [slots]. New face: swap F only.
F: Mara Venn,34, square jaw/soft chin, wide-set amber eyes, low straight brows, long straight nose, small mouth/full lower lip, mole below left eye, widow's-peak hairline, black low braid, olive skin, no makeup.
S: matte gouache, dry-brush grain, palette ink-blue/ochre/bone-red only; warm 3200K key upper-left, cool blue fill, ochre rim on hair, soft shadows, medium contrast.
TEMPLATE: F+S+[scene=rainy tram stop]+[pose=standing 3/4]+[wardrobe=rust coat]+[camera=50mm waist-up]. Never reword F/S.
SCENES (F+S unchanged): 1 rainy tram stop, rust coat, ticket in hand. 2 night bakery, flour apron, kneading dough. 3 windy rooftop, teal scarf, paper kite, full-body. Same mole/braid/jaw in all.
CHECK-any NO, regenerate: mole below left eye? wide amber eyes/low brows/long nose/small mouth? widow's peak+braid? warm key upper-left+ochre rim? 3 colours only? matte grain, no gloss/beauty filter? five fingers/hand?"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"gate: {len(ENTRY)} chars, need 1-1000"
    assert ENTRY.strip(), "gate: entry must not be only whitespace"
    for required in ("F:", "S:", "TEMPLATE:", "SCENES", "CHECK"):
        assert required in ENTRY, f"missing section {required}"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} chars -> {path}]")


if __name__ == "__main__":
    main()

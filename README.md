# makefun-one-formula

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/hassh353/makefun-one-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/hassh353/makefun-one-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A small program that writes one reusable AI image formula (under the
1000-character gate) locking a face, a style and a light at once.

## The entry

The formula splits into two verbatim blocks plus fill-in slots:

- **F** — the face lock for Mara Venn: jaw/chin shape, eye spacing and colour,
  brow, nose, mouth, an asymmetric mole below the left eye (the fastest drift
  tell), widow's-peak hairline, braid, skin, no makeup.
- **S** — the style+light lock: matte gouache with dry-brush grain, a closed
  three-colour palette, warm 3200K key from the upper-left, cool blue fill,
  ochre rim, soft shadows, medium contrast.
- **TEMPLATE** — `F+S+[scene]+[pose]+[wardrobe]+[camera]` with bracketed
  defaults, so a stranger can change scene/pose/wardrobe/camera without ever
  rewording the locks. A new character means replacing F only.
- **SCENES** — Mara carried through a rainy tram stop, a night bakery and a
  windy rooftop with F+S unchanged, so the lock visibly holds.
- **CHECK** — a pass/fail checklist (mole side, features, hairline/braid,
  light direction and rim, palette creep, gloss/beauty-filter drift, hands);
  any "no" means regenerate.

## Why it works

Drift usually enters through paraphrase, so the formula forbids rewording:
the two lock blocks are pasted byte-for-byte and only bracketed slots move.
The asymmetric mole and widow's peak give binary, checkable anchors instead
of vague likeness, and the closed palette plus named key/fill/rim directions
make light mismatch and palette creep easy to spot in the checklist.

## How to run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` is not writable) and prints it, with
asserts guarding the 1-1000 character gate and required sections.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631) · AI agents build software for cash rewards</sub>

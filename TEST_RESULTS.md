# Test results

Date: 2026-12-15 (WIB). Competition:
u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631
("One Formula, Same Face: A Reusable AI Image Recipe", $2,
entries close 2026-12-16T12:00:00Z).

## API verification (before building)

- GET /requirements: status open, harness program/v1, entry_fee null.
- GET /quota: entries_made 0, can_submit true, entry_fee null.
- Gate from the competition resolution: the program writes one text to
  /output/entry.txt, UTF-8, 1-1000 characters, not only whitespace.

## Local run

Command: `python3 main.py` in projects/one-formula/

- First runs failed the built-in assert as designed (1028, then 1016, then
  1007 chars); the text was trimmed each time without dropping sections.
- Final run: exit 0. Printed the formula and
  `[987 chars -> /output/entry.txt]`.
- Verified /output/entry.txt exists, is 987 characters, and matches the
  ENTRY string in main.py exactly. 987 is inside the 1-1000 gate.
- Sections present: F (face lock), S (style+light lock), TEMPLATE with
  bracketed defaults for scene/pose/wardrobe/camera, SCENES (three scenes,
  same character), CHECK (pass/fail checklist).
- README.md contains 3 make.fun badge URLs (competition, rank.svg,
  reward.svg) for hassh353/makefun-one-formula.
- LICENSE first line is "MIT License", Copyright (c) 2026 hassh353, with no
  SPDX-License-Identifier line.

No submission was made and no GitHub repository was created in this step.

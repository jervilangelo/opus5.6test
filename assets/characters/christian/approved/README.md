# Christian: approved design, version 2

**Concept A, Classic Newspaper Cartoon.** Chosen by the user on 2026-12-22. Use these files, not `concepts/`, as the reference for Christian.

**Version 2 (2026-12-22), at the user's request: he holds the book properly.** Closed, his fingers go behind it and his thumb over the cover. Open, it rests in both palms with the thumbs on the page edges. Face, proportions, clothes, burden and colours are unchanged. Version 1 is preserved in `concepts/concept-a/`.

- `christian-character-sheet.svg` / `.png`: all views, expressions and palette.
- `views/`: five poses and three expressions, transparent SVG and PNG.
- `christian-in-scene`: the opening image of *The Jail*, a test illustration only.
- `elements/<pose>/`: every layer on its own (head, neck, torso, arms, legs, ropes, book, burden), transparent SVG and PNG.
- `elements/expressions/`: the three expression heads.

A hand that holds the book is part of the `book` element, so the grip cannot drift from the book.

Each element SVG keeps its position from the full drawing in its `viewBox`, so elements of one pose realign when drawn in that coordinate space.
Layer order, back to front: `burden`, `arm-far`, `leg-far`, `leg-near`, `neck`, `torso`, `ropes`, `book`, `arm-near`, `rope-hauled`, `hand-far`, `head`.
In `standing`, `book` and `arm-far` come after `ropes` instead.

| Skin | Hair and ink | Tunic | Trousers | Burden | Patch | Book | Pages | Rope | Shoes |
|---|---|---|---|---|---|---|---|---|---|
| `#C68F60` | `#2B2521` | `#ECDCB6` | `#94765A` | `#B3A180` | `#C9B48A` | `#80543A` | `#F8EFD8` | `#D6BF8D` | `#86674D` |

## Model sheets and rig (Gate 2, awaiting the user's review)

- `model-sheets/`: turnaround, expressions, mouth shapes and hands, key poses.
- `rig/`: animeStudio characters, three-quarter and side view, each traced three times. `christian-movement-test.mp4` shows them moving.
- How they work: `docs/PHASE_02_MODEL_AND_RIG.md`.

Regenerate, from `scripts/character/`: `python3 approved.py`; render `/tmp/christian-approved/christian-a-concept-sheet.svg` and `christian-in-scene.svg` to PNG with `render.mjs`; then `node export_approved.mjs /tmp/christian-approved`.

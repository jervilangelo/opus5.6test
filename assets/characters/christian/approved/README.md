# Christian: approved design, version 1

**Concept A, Classic Newspaper Cartoon.** Chosen by the user on 2026-12-22. Use these files, not `concepts/`, as the reference for Christian.

- `christian-character-sheet.svg` / `.png`: all views, expressions and palette.
- `views/`: five poses and three expressions, transparent SVG and PNG.
- `elements/<pose>/`: every layer on its own (head, neck, torso, arms, legs, ropes, book, burden), transparent SVG and PNG.
- `elements/expressions/`: the three expression heads.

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

Regenerate the design files: `bash scripts/character/build.sh`, then `node scripts/character/export_approved.mjs a`.

# Christian: approved design, version 3

**Concept A, Classic Newspaper Cartoon.** Chosen by the user on 2026-12-22. Use these files, not `concepts/`, as the reference for Christian.

**Version 3 (2026-12-22), at the user's request: hands, wrists and book grip corrected.** Fingers wrap the cover that faces us, thumbs hold the page side. Face, proportions, clothes, burden and colours are unchanged. Version 1 is preserved in `concepts/concept-a/`; version 2's rig in `superseded-v2/`.

- `christian-character-sheet.svg` / `.png`: all views, expressions and palette.
- `views/`: five poses and three expressions, transparent SVG and PNG.
- `christian-in-scene`: the opening image of *The Jail*, a test illustration only.
- `elements/<pose>/`: every layer on its own (head, neck, torso, arms, legs, ropes, book, burden), transparent SVG and PNG.
- `elements/expressions/`: the three expression heads.

Each hand comes as `hand-*` (palm and wrist, behind the book) and `fingers-*` (digits over the book).

Each element SVG keeps its position from the full drawing in its `viewBox`, so elements of one pose realign when drawn in that coordinate space.
Layer order, back to front, for the three-quarter view: `burden`, `sleeve-far`, `leg-far`, `leg-near`, `neck`, `body`, `hand-far`, `hand-near`, `book`, `fingers-far`, `fingers-near`, `sleeve-near`, `head`, `face`.

| Skin | Hair and ink | Tunic | Trousers | Burden | Patch | Book | Pages | Rope | Shoes |
|---|---|---|---|---|---|---|---|---|---|
| `#C68F60` | `#2B2521` | `#ECDCB6` | `#94765A` | `#B3A180` | `#C9B48A` | `#80543A` | `#F8EFD8` | `#D6BF8D` | `#86674D` |

## Animation

- `animation-tests/`: approved tests A to D, the later actions E to G (robotic scratch voice, for lip timing only), and a 60 fps technical preview.
- `model-sheets/`: turnaround, expressions, mouths, reusable hands, actions, and before-and-after sheets.
- How it works, and how to rebuild everything: `docs/PHASE_02B_ANIMATION_REFINEMENT.md`.

# Gate 2B: Hands, Book Grip and Continuous Animation

**Status:** **approved by the user on 2026-12-22.** A refinement of approved Concept A, not a new concept. The face, hair, skin, proportions, clothes, burden, palette and line are the approved drawings, used unchanged.

## Why the old animation jumped
The version 2 rig swapped finished drawings of hands and books. Swapping is a jump by nature, and easing cannot hide it. Christian is now **drawn afresh for every frame from continuous numbers** (a `State`): joint positions, how open the book is, how far a page has turned, how the brows sit. Two neighbouring frames can only differ by a small movement.

## Files (`scripts/character/`)

| File | Purpose |
|---|---|
| `puppet.py` | Book, hands, face, limbs, and drawing one frame from a State |
| `motion.py` | Smooth tracks, walking and running, book actions, follow-through |
| `poses.py` | Approved still poses and the reusable hands, as States |
| `tests.py` | The four approval tests |
| `film.py` | Renders a test at any frame rate |
| `inspect_motion.py` | Measures joints, hands, book and feet, 240 times a second |
| `inspect_film.py` | Finds pops, flicker and repeated frames in a finished video |

`concept_a.py` and `christian.py` still supply the approved artwork.

## Hands
One hand (palm, four fingers, thumb) with fixed sizes. It **moves** between uses instead of being replaced: `grip` (holding and reading), `pinch` (turning a page), `free` (resting), `strap` (shoulder rope). `Hand.mix` blends any two.

Corrected anatomy: when a cover faces us we see his **fingers**, with the thumb behind; when the book is open his **thumbs** rest on the page margins and the fingers support the covers from outside. Version 2 had the near hand's thumb on the outer cover, which a real hand cannot do. Wrists now run straight into the palm.

## Book
A real three-dimensional object with fixed width, height and thickness, projected into the drawing. `turn` swings it from carried to reading, `phi` opens the covers, `leaf` turns a page.

**Attachment:** fingertips are placed on the book's own surface, and each arm is solved back from the hand. The book and hand cannot drift apart. During a regrip the hand moves clear of the edge before passing over it (`CLEAR`), so fingers never go through the book.

## Movement
- **Tracks** use monotone cubic (PCHIP) curves with softened acceleration: no overshoot, no mid-move stops.
- **Walking and running are one motion** whose speed changes. Each footprint is fixed from touch-down to lift-off, and the foot rolls over heel and toe.
- **Arms** shorten slightly as they fold towards us and ease near full reach, so elbows do not snap.
- **Anticipation** precedes each main action. The burden and hem trail on damped springs.
- **Texture** travels with each part, so speckle does not swim or flicker.
- Rendering is deterministic: the same time always gives the same frame. No crossfades are used.

## Rebuild
From `scripts/character/`, with `PW_ROOT` and `CHROME` set as in `PHASE_02_MODEL_AND_RIG.md`:
`python3 film.py a --out a.mp4` (also `b`, `c`, `d`; add `--fps 60`), `python3 inspect_motion.py`, `python3 inspect_film.py a.mp4`.
Needs FFmpeg and: Pillow, NumPy, SciPy, OpenCV, Shapely, resvg-py (all free).
Stills: `python3 approved.py <folder of version 2 view PNGs>` for the design and comparison sheets (that folder is `approved/views` at commit `fb1c523`), `python3 model_sheets.py`, then `export_approved.mjs`.

## Tools
**animeStudio** was the version 2 engine. Its hands and books are switchable drawings, so it cannot do this continuous hand work, and it is **no longer used for Christian**. Those rigs are kept in `approved/superseded-v2/`. **Motion Design Skills** still guides the look (ink, paper, hatching); its line boil is deliberately off, because it reads as flicker.

## Measured results
All four tests, 24 fps, 1920x1080 H.264. Joints were sampled 240 times a second; finished videos were compared frame by frame.

| Test | Length | Repeated frames | Planted foot slide | Longest arm stretch |
|---|---|---|---|---|
| A Book interaction | 14.0 s | 0 of 336 | not walking | 4.9% |
| B Movement transitions | 13.6 s | 0 of 326 | 0 | 1.6% |
| C Emotional transition | 9.6 s | 0 of 230 | not walking | 1.4% |
| D Continuous showcase | 25.0 s | 0 of 600 | 0 | 5.4% |

- No joint, hand or book position jumps: the largest irregularity between samples is 0.25 units (Christian is about 850 units tall), in the running feet.
- The most sudden picture changes were enlarged and checked. In B and D they are ordinary fast leg movement. In A it is the turned page settling (8.9 s), where a thin sliver of the leaf merges with the page beneath.
- The 60 fps preview of B is the same motion sampled more often, also with no repeated frames. It is a technical check, not the format for the series.

## Limitations (at the time; actions and speech were added in `PHASE_02C`)
- Two acting views, three-quarter and side, both facing right. He cannot turn between views on screen yet. Front view is a still pose only.
- The version 2 actions kneeling, weeping, pleading and stopping his ears are **not yet rebuilt** in the new system.
- Speech is not connected. The mouth shapes exist as drawings but do not yet blend in the puppet.
- The page turn is one leaf with a simple curl. Text is drawn as lines, not words.
- Checked by measurement, frame sheets and enlarged frames. **Timing and feel need the user's eye at normal speed.**
- Drawing takes roughly half a second a frame here, so a four-minute episode is about an hour of rendering.

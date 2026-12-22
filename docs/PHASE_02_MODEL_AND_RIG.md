# Gate 2: Christian's Model Sheets and Rig

> **The rig described here is superseded** by `PHASE_02B_ANIMATION_REFINEMENT.md`. Its files are in `approved/superseded-v2/`. The turnaround, expressions and mouth sheets remain current.

**Status:** built, **awaiting the user's review**. Based on approved Concept A, now at version 2 (the user's book-holding revision).

## Deliverables (`assets/characters/christian/approved/`)

| File | Contents |
|---|---|
| `model-sheets/christian-turnaround` | Front, three-quarter, side, three-quarter back, back |
| `model-sheets/christian-expressions` | Weary, distressed, hopeful, weeping, fearful, crying out, praying, pleading, resolved, reading |
| `model-sheets/christian-mouths-and-hands` | Mouths A to H and X for lip sync; five free hands (book grips are on the character sheet) |
| `model-sheets/christian-key-poses.png` | Eight poses made with the rig |
| `rig/christian-three-quarter-trace{1,2,3}.toon.json` | Acting and dialogue |
| `rig/christian-side-trace{1,2,3}.toon.json` | Walking, running, kneeling |
| `rig/christian-movement-test.mp4` | 1920x1080, 24 fps, 25 s, silent |

The movement test is **not an episode scene**. Its plain ground is a placeholder.

## Using the rig

Pose him by meaning, not by bone. Each control takes one value:

| Control | Values |
|---|---|
| `emotion` | `neutral sad hope weep fear cry pray earnest resolve read strain` |
| `arms` | `rest hold read strap pray weep ears plead point` |
| `body` | `stand bowed tall kneel` |
| `mouth` | driven by `say` with cues A to H, X |

Clips: `idle`, `walk`, `run`, `tremble`, `sob`. Blinking and breathing are automatic.
There is deliberately **no control that removes the burden**, and **the book is always with him**: in his hands, or tucked under the shoulder rope when he needs both (`rest`, `pray`, `ears`, and `weep` in the side view).

When changing an `arms` pose that involves the book, use a short blend (about 0.1 s). A slow blend lets the arm leave before the hand does.

## How it works

- **Bending ink.** Sleeves and trousers are the approved hand-inked shapes, bent smoothly by the bones. No paper-doll seams.
- **Line boil.** Each rig exists as three tracings of the same drawing. Alternating them makes the ink shimmer gently, as redrawn film does.
- **Limited animation.** 12 new drawings a second, each held for two frames of 24.
- **The grip is drawn as part of the book**, and each forearm is solved to meet it. When he clasps the book from the far side, a drawn arm replaces the bending one so its outline stays whole.
- **Arms follow the body** as he leans; **feet stay planted** on the ground.
- In Chapter 2 he puts "his fingers in his ears". He presses his whole hand over the ear, because a pointed finger landed on his temple and read as a different gesture. Keep it that way.

## Rebuild

From `scripts/character/`:

1. In any folder outside the repository: `npm install @anime-studio/core@0.6.2 @anime-studio/cli@0.6.2`. Set `TOON_ROOT` to it.
2. Set `PW_ROOT` to the folder holding the `playwright` package, and `CHROME` to a Chromium binary if needed.
3. `python3 model_sheets.py`, then `python3 rig.py`, then `python3 movement_test.py`. Render the sheet SVGs to PNG with `render.mjs`.

Also needs FFmpeg and Python packages Pillow, NumPy and OpenCV. The test takes about a minute to render. `christian.py` holds the new drawings, `rig.py` the skeleton, poses and cycles.

## Checks

- All six rigs pass `toon validate`. Schema only.
- `toon debug` reported no findings on all four shots of the current version.
- Reviewed by eye from contact sheets and full-size stills, not by watching at speed. **The user should judge timing and feel by playing the video.**

## Limitations

- The rig faces right in two views. It can be mirrored to face left, which also swaps the patch and book side. Front and back are drawings only.
- Not made yet: sitting, lying in bed, gaze direction, turning from one view to another.
- Emotions and hands switch in one drawing rather than blending, as in the period style.
- Lip timing for "What shall I do?" was set by hand. No voice exists yet.

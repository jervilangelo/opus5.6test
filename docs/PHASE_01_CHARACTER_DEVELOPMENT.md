# Phase One: Christian's Character Development

**Status:** complete. **The user selected Concept A on 2026-12-22 (Gate 1 passed).** Approved files: `assets/characters/christian/approved/`.

## Where everything is

| What | Path |
|---|---|
| Editable SVG, 8 views + concept sheet per concept | `assets/characters/christian/concepts/concept-{a,b,c}/` |
| PNG previews | `assets/characters/christian/previews/` |
| Side-by-side comparison (SVG + PNG) | `assets/characters/christian/comparison/` |
| *The Jail* opening-image tests (SVG + PNG) | `assets/characters/christian/test-scenes/` |
| Drawing source | `scripts/character/` |

Views: `standing`, `three-quarter`, `profile`, `reading`, `burden`, `expression-neutral`, `expression-distressed`, `expression-hopeful`.
The view SVGs have transparent backgrounds. PNG previews sit on cream paper.

## The three concepts

| | A: Classic Newspaper Cartoon | B: Hand-Drawn Storybook | C: Vintage Television Cartoon |
|---|---|---|---|
| Build | Largest, roundest head; pear-shaped tunic | Tall and narrow, about 4 heads | Broad and grounded, about 3.5 heads |
| Adult cue | Stubble, tired eyes | Thin moustache, chin hairs, eye creases | Brush moustache, square jaw, shoulders |
| Line | Thin dip-pen | Doubled sepia pencil | Thick-and-thin brush |
| Colour | Flat ink printed slightly off-register | Watercolour with pooled edges, crayon hatching | Opaque cel paint, one dry-brush shadow |
| Costume | Plain patched tunic, simple shoes | Knee tunic, rope belt, neckcloth, wrapped ankles | Torn hem and sleeves, sash, patched knee |
| Burden | Roped lumpy bale | Tall gathered sack, many patches | Lopsided bundle, corners knotted on top |
| Strength | Simplest, most nostalgic, cheapest to draw | Tenderest and most painterly | Clearest silhouette and acting |
| Risk | Nearest to its Peanuts mood reference; youngest face | Texture is heaviest to animate; quietest silhouette | Line could drift modern if made uniform |

**Outcome: the user chose Concept A.** The recommendation made before that choice was Concept C, keeping its line thick-and-thin and borrowing B's softer washes for backgrounds.

## Artistic decisions

- **Original, not Peanuts.** The reference is mood only: restraint, warmth, silence. A's head was made smaller and longer and its nose redrawn after review flagged that it sat too close to that construction. No signature costume, hair or linework is borrowed. This is a visual judgement, not a legal clearance.
- **Filipino and adult.** Medium-brown skin, straight black hair, a broad soft nose and dark eyes, all drawn plainly. Age comes from facial hair, tired eyes and body proportion.
- **The burden is sin and guilt**, so it is never removed, never tidy and never a travel pack. An early version of C with a bedroll looked like hiking gear and was rejected.
- **World.** A plain thatched cottage in timeless countryside. No modern or specifically Philippine setting.
- **Palettes** stay near the draft in `CHARACTERS_AND_ASSETS.md`, tuned per medium. Exact hex values are printed on each concept sheet and stored in `scripts/character/styles.py`. The draft palette table was left unchanged until a concept is chosen.

## Technical approach

`scripts/character/` is a small drawing engine in standard-library Python:

- `inkpen.py`: every line is a filled, variable-width ink shape with seeded wobble, not an SVG stroke.
- `styles.py`: the three media (pen settings, palettes, SVG texture filters).
- `figure.py`: joints, layer order, poses. `concept_a.py`, `concept_b.py`, `concept_c.py`: each concept's own shapes and faces.
- `scenery.py`: the test scenes. `build.py`, `render.mjs`, `build.sh`: output.

Rebuild everything (about 2 minutes): `bash scripts/character/build.sh`
Needs Python 3 with Pillow, Node, and Playwright with Chromium. Set `CHROME` to a browser path if Playwright cannot find one. Same seeds give the same SVG.

Each figure is layered into named groups: `burden`, `arm-far`, `leg-far`, `leg-near`, `neck`, `torso`, `ropes`, `book`, `arm-near`, `head` (with `hair` and `face` inside).

## Skills inspected

| Skill | Licence | Finding |
|---|---|---|
| animeStudio 0.6.2 (`@anime-studio/*`, npm) | MIT | **Fits the animation stage.** Its built-in character kit is clean flat vector, so it was not used for the design. Its SVG importer was tested, see below. |
| Motion Design Skills, `hand-drawn-cartoon` | MIT | **Its art rules were followed**: warm ink, never pure black, paper always present, hatching instead of gradients, boiling line for later. Its starter is simple geometric SVG, so the drawing was done with our own engine. |
| Explainer Video Skill | MIT | Remotion assembly, useful later. Its bundled image and voice adapters call Gemini and ElevenLabs, which need keys and may cost money. **Not used.** |

No paid API or service was used. Sheet lettering uses Patrick Hand and Caveat Brush; licences are in `scripts/character/fonts/`.

### animeStudio feasibility test
Copies of the three-quarter and burden drawings were renamed to its `part:name@bone` convention and imported. All three concepts passed `toon validate` with every layer present, and rendered with ink and paint textures intact, including a test bend at the spine and head. **This was a throwaway test. No rig has been made.**

## Review and iteration

Rounds of rendered review, then an independent review by a separate agent that had not seen the work being made. Its scores, **before** the fixes below: A 6.5, B 6.5, C 7.5.

Corrected during review: childlike proportions; long profile nose; elbows bending forwards; angry profile brows; blotchy hair and paint; C's pack-like burden; severed-looking far hand; square shoulders; ring-shaped thumbs; heavy profile hair; C's pouting smile; A's shoes matching his skin; B's sack too smooth to look heavy. The artwork was not re-scored after these fixes.

## Limitations

- The art is code-drawn. It reads as hand-made, but a human illustrator's line would be freer. If that matters, use the chosen concept as the model sheet for hand redrawing in Krita or Inkscape (both free) and import that.
- Textures are SVG filters. Chromium renders them as intended; other SVG viewers may differ, so judge from the PNGs.
- Textures stay fixed to each part. How they behave in motion, and how long B's filters take per frame, is untested.
- Arms and legs are single layers now. A real rig needs upper and lower limbs, a back view, more hands and mouth shapes. That is Gate 2 work.
- The three test scenes share one composition on purpose, so only the character and medium differ. They are not approved backgrounds.

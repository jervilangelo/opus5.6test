# Production Progress and Decision Log

**Updated:** 2026-12-22  
**Stage:** Christian and Evangelist approved in design. Evangelist's animation **awaits the user's review.**

## Decisions
- **2026-12-22: the user chose Concept A (Classic Newspaper Cartoon)** as Christian's permanent design, Reference files: `assets/characters/christian/approved/`. Concepts B and C are kept as history only.
- **2026-12-22: the user asked for the book to be placed properly in his hand.** Done as design version 2, across the design, model sheets, rig and movement test. Rule from now on: the book is always truly gripped, or visibly tucked under his rope. It never floats and never disappears.
- **2026-12-22: the user confirmed Concept A as permanent and asked for hands, book grip and animation smoothness only.** Design version 3. The animation quality standard in `CLAUDE.md` now applies to all characters and episodes.
- **Animation engine:** Christian moved from animeStudio rigs to our own continuous puppet, because switchable drawings caused the jumps.
- **2026-12-22: the user approved Christian's refined hands, book grip and animation (tests A to D).**
- **Evangelist must not look like a monk:** no hood, robe or rope belt.
- **2026-12-22: the user approved Evangelist's design.**
- **Shared props belong to the scene**, not to a character's hand (`scene.py`, `parchment.py`), so they can change hands without a swap.

## Completed
- **Gate 2D:** Evangelist walking, speaking and pointing; the parchment scene with Christian. See `docs/PHASE_02D_EVANGELIST_ANIMATION.md`.
- **Gate 2C:** kneeling, praying, weeping, pleading and stopping his ears; speech; Evangelist's proposed design. See `docs/PHASE_02C_ACTIONS_SPEECH_EVANGELIST.md`.
- **Gate 2B:** corrected hands (5 reusable uses), true book grip, continuous motion, four approval tests, before-and-after sheets, two inspection tools. See `docs/PHASE_02B_ANIMATION_REFINEMENT.md`.
- **Gate 2 for Christian:** turnaround with back views, 10 expressions, 9 mouth shapes, 5 free hands plus book grips, 8 key poses, two working rigs and a 25-second movement test. See `docs/PHASE_02_MODEL_AND_RIG.md`.
- Approved design exported as full views and separate elements (SVG and transparent PNG).
- Durable creative brief, production bible, asset bible and planning storyboards for both chapters.
- Three Christian concepts (A newspaper, B storybook, C vintage television), each with 5 poses, 3 expressions, palette and concept sheet, in SVG and PNG.
- Side-by-side comparison sheet.
- Three static test illustrations of the opening image of *The Jail*.
- The three candidate skills inspected for capability, licence and dependencies.
- animeStudio import feasibility tested on all three concepts (passed; test files not kept).
- Independent visual review, with its findings fixed.
- Full record: `docs/PHASE_01_CHARACTER_DEVELOPMENT.md`.

## Not yet completed
- Evangelist's animation not yet approved.
- Real voices not chosen; speech tests use a temporary robotic voice.
- No front or back rig (those views are drawings only), sitting pose or lying-in-bed pose.
- No other characters, approved backgrounds or props.
- No illustrated storyboards, animatic, narration, audio or video.

## Fixed instructions
- Christian is a brown-skinned Filipino adult with black hair, book and burden, in an original vintage cartoon language. No direct Peanuts imitation.
- The user must approve each gate before the next.
- Preserve the two chapter titles and the theological substance.
- The burden stays on Christian through both chapters.
- No paid APIs or services without the user's approval.

## Next concrete action
**Wait for the user's review of tests H and I.** Suggested next, on approval: design the remaining Chapter 1 and 2 characters (Christian's wife and children, Obstinate, Pliable), one approval at a time. Do not start other characters, environments, storyboards or episodes before approval.

## Pending decisions
- Whether animeStudio has any remaining role, such as scene assembly. It no longer animates Christian.
- Final dialogue and episode run times.
- Voices and music licences.

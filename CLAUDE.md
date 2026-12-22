# Instructions for Claude Code / Opus

## Project and immediate mission
You are continuing the *The Pilgrim's Progress* 2D animated adaptation described in this repository. **Do not infer past session state. This repository is the durable source of truth.** Begin by reading every file under `docs/`.

**Current checkpoint: Gate 2 passed for Christian.** The user approved Concept A, then his refined hands, book grip and animation, on 2026-12-22 (`assets/characters/christian/approved/`). **Do not redesign him.** His remaining actions and speech are built, and **Evangelist's design is proposed and awaits approval** (`docs/PHASE_02C_ACTIONS_SPEECH_EVANGELIST.md`). Do not animate Evangelist or start other characters, backgrounds or episodes until the user approves. See `docs/PROGRESS.md` for the next action. The Phase 1 instruction below is kept for the record and is complete.

*Phase 1 (done):* Your immediate deliverable is **three visually distinct original concepts of Christian**, each shown holding his book and wearing his burden. Provide inspectable previews (not just verbal descriptions). Stop and obtain user approval before fixing a canonical design. Do not begin storyboards/animation/rendering yet, except the planning storyboards already documented.

## Creative constraints
- Original nostalgic 2D vintage cartoon, soft watercolors, crayon/paper texture, limited animation, rounded proportions, imperfect linework; Peanuts/Charlie Brown is a *mood reference* only, not a template to copy.
- Christian is a visibly adult Filipino-looking man with medium-brown skin, short black hair, simple expressive eyes, humble worn clothes, a heavy tied cloth bundle on his back, and a well-worn Scripture book.
- Avoid ethnic stereotypes and children's proportions that erase his adult identity.
- Timeless allegorical environment, not a modern Philippines relocation.
- Maintain exact recurring character proportions, palette, clothing, props, rigs, and voice choices in a versioned style bible after approval.
- Preserve the theological content of sin, conviction, coming judgment, the urgency of salvation, Scripture, and the promise of eternal life. Do not flatten the story into motivational self-help.
- Christian keeps his burden through both episodes. Do **not** show the Cross, remove the burden, or enter the Slough of Despond.
- Two user-defined chapter names: **The Jail**; **Conviction of the Necessity of Flying**.
- No paid APIs or new external services without the user's approval. Avoid unlicensed Peanuts music, characters, or backgrounds.

## Animation quality standard (applies to every character and episode)
Set by the user on 2026-12-22. "Limited animation" describes the style, **not** permission to skip movement.
1. **Move, never swap.** No switching between finished drawings, no crossfades between poses, no teleporting props. Draw each frame from continuous values (`scripts/character/puppet.py`).
2. **Every action has a beginning, a progression and an end**: anticipation, eased travel along an arc, settle. That includes blinks.
3. **Held props are gripped.** Fingers follow the object's surface and the arm is solved from the hand. Fingers show on the side facing us, thumbs on the other. Props keep one size.
4. **Feet are planted** from touch-down to lift-off. No sliding.
5. **Nothing flickers.** Line and texture stay with their part. No line boil unless the user asks.
6. **24 fps, a new drawing every frame.** Never raise the frame rate to hide a fault.
7. **Check before showing:** run `inspect_motion.py` and `inspect_film.py`, then look at the flagged frames enlarged. A clean render is not proof of good animation.
8. Christian's burden is always on him, and his book is always held or visibly stowed.

## Workflow and checkpoints
1. Read documentation and compare toolchain feasibility, dependencies and licenses; do not assume disparate animation skills can be combined.
2. Set up documented directories for `assets/characters`, `assets/backgrounds`, `assets/props`, `scripts`, `storyboards`, `audio`, `scenes`, `renders`, `docs`.
3. Generate three Christian design previews and an accessible visual comparison; clearly record any limitations.
4. **STOP: obtain character design approval.**
5. Only then produce model sheet/turnarounds/expression sheets/poses/layered SVG/rig and lock as canonical version.
6. Obtain visual-style and other-character approval; then environments/props; then storyboards; then animatic/narration; then episode rendering and QA.
7. Make frequent Git commits with meaningful messages; preserve prior approved assets, changelogs, and progress notes.
8. At the end of each work session update `docs/PROGRESS.md` with completed work, decisions, open issues and the exact next action.

## Visual and video targets
16:9, 1920×1080, 24fps, H.264 MP4, English narration, optional English subtitles, approximately 3–5 minutes per chapter if meaningful. Limited character movements and thoughtful pauses are preferable to flashy transitions. Use original or licensed gentle piano/acoustic music, if music is used.

## Candidate skills (verify before use)
- https://github.com/denerFernandes/animeStudio
- https://github.com/PHANTOMTONYT/motion-design-skills
- https://github.com/lubomier/explainer-video-skill

Use them only where verified and practical. Aim for reproducible editable SVG assets and a local render pipeline. Follow the actual install instructions from their repositories rather than unverified commands.

## Grounding
Read supplied passages and the curated scene outlines in `docs/STORYBOARD_01_THE_JAIL.md` and `docs/STORYBOARD_02_NECESSITY_OF_FLYING.md`. Adapt dialogue thoughtfully without claiming it is verbatim when condensed. All descriptions and storyboards in this repository are *planning*, not completed production assets.

# Production Bible — *The Pilgrim's Progress*

## Purpose
Create a recurring, theologically faithful series of original hand-drawn-style 2D shorts adapting John Bunyan's *The Pilgrim's Progress* chapter by chapter. The first two user-selected chapters are **The Jail** and **Conviction of the Necessity of Flying**. This is a production specification, not a record of finished footage.

## Creative direction
- Nostalgic 1960s–70s illustrated television-cartoon warmth, minimalist linework, muted earth tones, soft watercolor/crayon textures, visible paper grain, restrained timing, silent reaction beats and gentle transitions.
- Reference the *simplicity and emotional tone* of Charlie Brown/Peanuts, but create original character silhouettes, expressions, wardrobes, compositions, backdrops, music and title treatment. Do not trace or replicate Peanuts characters.
- Maintain serious, compassionate storytelling despite approachable visuals.
- Time/place: Bunyan's timeless allegorical world; **Christian's Filipino appearance does not change the story's historical/allegorical setting**.
- No modern anime, photorealism, glossy 3D, neon effects, rigid generic corporate vectors, excessive movement, or sensational fiery imagery.
- The Dreamer/Bunyan is a separate character from Christian.

## Theology and adaptation guardrails
1. Christian's burden signifies guilt and sin, **not merely psychological distress**. It stays on his back in both initial chapters.
2. Christian reads Scripture; conviction and coming judgment are real within the allegory.
3. Evangelist directs Christian toward the light and wicket gate; the gate remains far away and initially unseen.
4. Christian's flight emphasizes salvation's urgency and discipleship's cost, without implying indifference toward his family.
5. Obstinate loves the security of the familiar; Pliable is persuadable. Do not caricature them as demonic.
6. Christian hopes for an incorruptible heavenly inheritance. Avoid falsely suggesting salvation by personal effort.
7. Do not anticipate the Cross or the Slough of Despond in these episodes.
8. Preserve substantial Bunyan quotations, distinguish verbatim lines from adapted paraphrases, and check all citations/wording against the user's source or a public-domain edition.

## Target format
- Two discrete episodes, ~3–5 minutes each initially (adjust for pacing/faithfulness).
- English male reflective narrator; distinct restrained character voices.
- 1920×1080, 16:9, 24fps H.264 MP4; optional SRT captions.
- Calm acoustic/piano instrumentation only if original/licensed; ambient countryside, gentle night sounds, purposeful pauses.
- Sound should never trivialize conviction or judgment.

## Candidate technical stack — investigate, do not assume compatibility
- Claude Code/Opus: development coordination and production documentation.
- animeStudio: candidate 2D character rigging/movement engine.
- Motion Design hand-drawn-cartoon skills: candidate artwork treatment/animation techniques.
- Explainer Video Skill: candidate scripts, narration and assembly.
- Inkscape/SVG: character and prop authoring.
- Remotion/JS or an alternative validated timeline: scene composition and rendered video.
- FFmpeg: audio/video encoding and assembly.
- Local Kokoro or Piper TTS: optional generated narration; test licensing and voice suitability.
- Paid Kling/ElevenLabs: **not authorized by default**.
Evaluate these tools in a small prototype before committing to a stack.

## Multi-role production responsibilities
- Creative director: alignment and continuity.
- Bunyan/theological reviewer: doctrinal and textual faithfulness.
- Writer: scene adaptation and dialogue.
- Storyboard artist: shot sheets, camera positions, transitions.
- Character designer: model sheets, expressions, body rigs.
- Background/prop artist: visual continuity.
- Animation engineer: movement, rigging, shots, camera.
- Audio engineer: TTS/voice, pacing, original/licensed music and SFX.
- QA: theological checks, subtitles, asset consistency, render quality.
These can be Claude subagents/custom workflows, not necessarily installed products.

## Recommended directory structure
```text
assets/
  characters/
  backgrounds/
  props/
audio/
  narration/
  sfx/
  music/
docs/
  PRODUCTION_BIBLE.md
  CHARACTERS_AND_ASSETS.md
  STORYBOARD_01_THE_JAIL.md
  STORYBOARD_02_NECESSITY_OF_FLYING.md
  PROGRESS.md
scripts/
scenes/
storyboards/
renders/
```

## Approval gates
**Gate 1:** three Christian concepts -> user selects one.
**Gate 2:** final rig-ready Christian and cast model sheets, palette, outfits.
**Gate 3:** locations, props and scene treatments.
**Gate 4:** Chapter I storyboard and Chapter II storyboard independently.
**Gate 5:** timed animatics and narration.
**Gate 6:** final episode renders after visual/audio/theological QA.

No automated jumping between gates. Approval outcomes and asset references must be written into `docs/PROGRESS.md`.

## Production output per scene
Scene title, duration, panel/shot ID, visual, camera angle, character placement, pose and emotion, dialogue/narration, movement timing, setting/props, audio, transition and theological note. Generate illustrated panels after asset approval; this documentation's scene list provides the initial shot plan.

## Source treatment
The user supplied an original-text excerpt of both chapters in this ChatGPT discussion. These docs retain crucial narrative and quotations and do not pretend to be a full canonical text edition. Before recording final dialogue, compare against the user-supplied passage and a trustworthy public-domain edition.

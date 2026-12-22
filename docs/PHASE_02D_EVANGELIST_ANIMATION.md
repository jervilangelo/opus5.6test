# Gate 2D: Evangelist Animated

**Status:** the user approved Evangelist's design on 2026-12-22. His animation (tests H and I) **awaits the user's review**. Same quality standard as Christian.

| Test | What happens |
|---|---|
| H, 17 s | Evangelist walks in, stops, asks "Wherefore dost thou cry?", then points: "Do you see yonder shining light?" |
| I, 34 s | With Christian: the question and answer, the parchment handed over, unrolled and read with a camera move in and back, "Whither must I fly?", and the light pointed out |

Test I is an acting and prop test on a plain ground, **not an episode scene**. Its lines come from `STORYBOARD_01` and `STORYBOARD_02`. Bunyan's wicket-gate exchange, which comes before the light, is left out here for length and belongs in the episode.

## How it works (`scripts/character/`)
- **One engine, two people.** `puppet.py`, `motion.py` and `speech.py` take their measurements from the character. Evangelist has his own height, limbs, stride and stance.
- **Coat:** the skirt spreads with his stride and trails on a damped spring, so it swings on after he stops. The satchel rocks the same way.
- **Two in a frame (`scene.py`):** Evangelist's puppet is mirrored to face Christian.
- **The parchment (`parchment.py`) belongs to the scene, not to a hand.** It is drawn once, between palms and fingers, and each hand is solved to a point on it. Christian's fingers close before Evangelist's open, so it is always held and never swapped. Its lettering is stored as outlines and is never mirrored.
- **Camera:** `CAM` is a smooth track of centre and scale. The paper and ground scale with it.

## Checks
| | H | I |
|---|---|---|
| Repeated frames | 12 of 408, all before he enters the empty stage | 0 of 816 |
| Largest joint irregularity | 0.07 units | 0.22 units |
| Longest arm stretch | 1.6% | 3.9% |
| Planted foot slide | 0 | they stand still |

The most sudden picture changes were ordinary: his foot entering at the edge of frame (H), and mouths opening on words (I). An early render of H showed his mouth snapping shut after "cry". Mouths now settle over about six frames at the end of a line, and tests F and G were re-rendered with the same change.

Christian's approved artwork was compared shape by shape after the shared code changed: identical.
Checked by measurement and enlarged frames, not watched at speed.

Rebuild: `python3 film.py h`, `python3 scene.py`, `python3 inspect_motion.py h i`, `python3 evangelist_sheets.py`. Needs `fonttools` and `brotli` as well as the packages in `PHASE_02B`.

## Still open
- Characters cannot turn between views on screen. Evangelist points behind himself without turning his head.
- Both still use temporary robotic voices.
- Christian holds the parchment open at the end. Where he keeps it afterwards needs a decision for the episode.

# Gate 2C: Christian's Remaining Actions, Speech, and Evangelist's Design

**Status:** the user approved Christian's refined hands, grip and animation on 2026-12-22. The work below follows from that. **Evangelist's design awaits approval.** The new actions and speech await the user's review.

## Christian's remaining actions
Same continuous puppet and quality standard as `PHASE_02B`. His approved artwork is unchanged: every drawn shape was compared before and after the code changes, and all are identical.

| Test | Action | Storyboard use |
|---|---|---|
| E, 19 s | Stows the book, kneels one knee at a time, prays, weeps, rises, takes the book out | Chapter 1, loneliness and prayer |
| F, 16 s | Weeps with a hand to his eyes, reaches out and says "What shall I do to be saved?" | Chapter 1 |
| G, 12 s | Stows the book, stops his ears and runs, crying "Life! Life! Eternal life!" | Chapter 2, departure |

- **Stowing:** when he needs both hands, the book goes under his shoulder rope, and the rope is drawn over it (`stow`). It is never dropped or hidden.
- **Kneeling** (`motion.Kneel`): the toes stay planted while he goes down over them. Getting up is the same path backwards.
- **Hands on the face** (`headpoint`): a hand at his eyes or ears is fixed to a place on the head, so it stays there as the head moves.
- **Stopping his ears:** whole hand over the ear, as decided earlier. A pointed finger read as a different gesture.

## Speech (`speech.py`)
The approved mouth shapes are now blendable outlines. Each spoken sound pulls the mouth towards its shape, neighbours overlap, and the lips arrive slightly before the sound. His feeling stays in the mouth while he talks.

**The voice in tests F and G is a robotic scratch voice** (espeak-ng, free and local). It is only for judging the lips and must not be used in the series. A real recording needs its sound timings supplied in the same form: a list of (second, sound). Timings used so far are saved in `speech_cues.json`.

## Evangelist (`evangelist.py`, `assets/characters/evangelist/proposed/`)
From the brief: mature, kind, dignified and urgent, simple earth-tone clothes, compassionate eyes, holds a parchment.

- About sixty, weathered brown skin, wavy grey hair, short grey beard, lines at the eyes.
- Taller and straighter than Christian, so the pair read apart even as silhouettes.
- Plain travelling preacher: long open coat, cream shirt, moss scarf, leather satchel for his parchments. **An early draft with a hood and rope belt was dropped because it made him look like a monk.** Keep those off him.
- Parchment rolled with a red tie, or open: *Fly from the wrath to come*.
- He uses the same puppet with his own measurements, so he is ready to animate once approved. **He has not been animated yet**, and his coat in motion is untested.

Rebuild from `scripts/character/`: `python3 film.py e` (also `f`, `g`), `python3 actions_sheet.py`, `python3 evangelist_sheets.py`, then `render.mjs`. Scratch voice only: `pip install espeakng-loader`.

## Checks
| Test | Repeated frames | Largest joint irregularity | Longest arm stretch |
|---|---|---|---|
| E | 0 of 456 | 0.08 units | 0.5% |
| F | 0 of 384 | 0.27 units | 1.6% |
| G | 0 of 288 | 0.21 units | 2.8%, planted feet slide 0 |

The most sudden picture changes were running feet (G) and his mouth opening and closing on words (F), seen enlarged. Films were checked by measurement and frames, not watched at speed.

## Still open
- No turning between views on screen. No sitting or lying-in-bed action.
- Real voices are not chosen.

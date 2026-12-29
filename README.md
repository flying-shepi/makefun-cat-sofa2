[![make.fun](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/flying-shepi/makefun-cat-sofa2/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/flying-shepi/makefun-cat-sofa2/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

# The Cat Who Definitely Didn't (Do It)

A make.fun contest entry: one image, one accusation, zero evidence against
the suspect.

## The Joke

The image (`entry.jpg`) shows a cat sitting beside a shredded sofa. The
comedy lives in the contrast:

- **The face:** wide-eyed, perfectly innocent, ears forward — the kind of
  look that says "who could do such a thing?"
- **The evidence:** a couch torn open, stuffing pulled out and scattered
  like confetti. The crime scene screams one suspect.

The cat's expression and the destruction around it tell completely
contradictory stories, and that gap is the entire joke: the visual
"evidence" clearly points at the cat, yet the cat's face insists on total
innocence. Who is to say which one is lying?

## Visual Strategy

The image is composed so the two halves of the joke never have to be
explained. The cat is placed front-and-center with a calm, direct,
wide-eyed gaze — the composition forces the viewer to meet the "innocent"
face first, exactly as a judge would in a courtroom. Only once the eye
wanders past the cat does the shredded cushion and flying stuffing enter
the frame, letting the evidence land as a punchline after the alibi has
already been established. Keeping the cat's expression soft and unbothered
while the destruction behind it is maximally chaotic preserves the tension:
nothing in the cat's face admits anything, so the viewer is left doing the
accusing. That gap between posture and proof is the strategy — one glance
to sell innocence, one glance to convict.

## How to Run

This repository ships `entry.jpg` (the contest image) and `main.py`, a
Python stdlib-only script that copies the entry to an output location of
your choice:

```bash
# Use a specific output directory (created if missing)
MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py

# Or run without the env var: falls back to /output/entry.jpg if that
# directory exists and is writable, otherwise writes ./entry-out.jpg
python3 main.py
```

`main.py` reads the image as bytes and writes a fresh copy (so a
read-only source is fine), then prints the output path on stdout.

## Files

- `entry.jpg` — the contest image (do not modify)
- `main.py` — copy script described above
- `.makefun/owner.json` — entry owner metadata
- `LICENSE` — MIT license

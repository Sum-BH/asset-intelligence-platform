# Presentation — Predict, Price, Audit

A 56-slide walkthrough of all three portfolio projects (AIP, AEE, SIE) for a
non-specialist audience: hiring managers, operations leadership, interviewers.
It lives in this repo because AIP is the first project in the series; it covers
all three.

Published copy (private, owner-only):
<https://claude.ai/artifact/Eg53P19drnhVbr4cFaaY6n>

## What is here

| Path | What it is |
|---|---|
| `deck.html` | **Open this.** Self-contained local copy — all 56 slides stacked, CSS inlined, scales to the browser window. No build step, no server. |
| `speaker-notes.md` | The per-slide notes (what to emphasise, what to concede, which figure to lead with). Not shown on the slides. |
| `source/deck.json` | Slide order and the ten section descriptions. The index. |
| `source/deck.css` | The single shared stylesheet. |
| `source/slides/*.html` | One file per slide — a `<section>` fragment, not a standalone page. |
| `build_deck.py` | Builds `deck.html` and `speaker-notes.md` from `source/`. |
| `measure_slides.py` | Estimates each slide's rendered height, to catch content clipped off the bottom. |

## Editing a slide

Edit the fragment in `source/slides/`, never `deck.html` — it is generated and
your change would be overwritten. Then, from the repo root:

```bash
python docs/presentation/measure_slides.py p1-honest   # does it still fit?
python docs/presentation/build_deck.py                 # regenerate both outputs
```

Both scripts are standard library only, so they run from a bare checkout with
no environment set up. `measure_slides.py` exits non-zero if any slide is over
budget, so it can be wired into a check if that is ever wanted.

## What it covers

1. **Problem statement** — `problem-world`, `problem-three`, `problem-gap`
2. **Executive summary** — `exec-what`, `exec-scale`, `exec-principle`
3. **Process, in detail** — 12 slides for Project 1, 12 for Project 2, 10 for
   Project 3, plus 4 on how the three connect without depending on each other
4. **Key findings and where to apply them** — `findings-top`, `findings-apply`
5. **Worked examples** — one gearbox traced through all three systems; one
   frozen sensor traced across 31 days
6. **Beyond industry** — the three-ingredient pattern, five other fields, and a
   hospital ward worked through in full

## On the figures

Every measured figure on these slides is traceable to the `NUMBERS.md` of the
repo it came from — AIP, AEE or SIE. Figures described as illustrative (the
day-by-day sensor narrative, the hospital mapping) are labelled as such on the
slide itself.

**Re-checked 2026-12-13, and four figures were wrong.** The aggregate counts on
`exec-scale` and one footer on `p3-results` were re-derived from the repos
rather than trusted: the test total was stale (SIE had gained two tests), and
the decision-record and measured-figure counts had been wrong since the deck
was first written. A statement on `p1-honest` also described the unused bearing
dataset as a deferral when the repo owner had since made it a permanent scope
decision. See AIP's `plan.md` §25. If you change a figure here, re-derive it
from the source repo; do not copy it from another slide.

## Layout constraint

A slide is 1920x1080 with 128px padding, leaving **824px of usable height**.
Content past that is clipped, and nothing in a browser warns you — which is how
28 of the first 42 slides came to overflow before `measure_slides.py` existed.
Run it after any edit. A two-line `h2` alone costs 76px, and tables are the
usual culprit. It flags anything over 800px, keeping 24px in hand for
font-metric error; it is an estimate, not a renderer, so treat 780–824 as "look
at it" rather than a pass.

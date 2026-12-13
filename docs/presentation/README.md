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

`deck.html` is generated from `source/`. Edit `source/`, not `deck.html`.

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
repo it came from — AIP, AEE or SIE — and was checked against that file when
the deck was built. Figures described as illustrative (the day-by-day sensor
narrative, the hospital mapping) are labelled as such on the slide itself.

## Layout constraint

A slide is 1920x1080 with 128px padding, leaving **824px of usable height**.
Content past that is clipped. If you edit a slide, re-check the fit — a
two-line `h2` alone costs 76px, and tables are the usual culprit.

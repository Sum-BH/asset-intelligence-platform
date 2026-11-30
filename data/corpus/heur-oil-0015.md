---
doc_id: heur-oil-0015
title: Oil analysis and wear-particle trending
source_type: authored
tags: [lubrication, oil-analysis, wear-particles]
author: Sumedh Bhalerao
date: 2026-11-30
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Rising wear-metal concentrations (iron, copper, chromium, etc.) in a periodic oil sample, or a rising PQ (particle quotient) index, without necessarily any vibration or temperature symptom yet.
## Heuristic
Rate of change matters more than any single absolute value: a wear-metal trend that is accelerating (each sample interval shows a bigger jump than the last) indicates an active, worsening failure mode; a trend that has leveled off at an elevated-but-stable level often indicates a benign break-in or a stabilized wear process. Cross-reference wear-metal identity against the component map - iron points to steel wear surfaces (gears, races, shafts), copper/lead/tin point to bronze bushings or babbitt bearings, chromium points to rolling-element bearings or rings - so the metal identity narrows which component to inspect before any teardown.
## Action window
Accelerating trend: shorten the resample interval and cross-check against the relevant vibration/thermal heuristic for the implicated component rather than waiting for the next scheduled sample. Leveled-off elevated trend: continue normal interval, note as a new (not original) baseline.
## Pitfalls
A single elevated sample is often a contaminated sample (bad bottle, sampling port not flushed) rather than a real event - confirm on a second sample before acting, exactly as with the hydraulic-contamination heuristic. Top-up oil dilutes wear-metal concentration without the underlying wear rate having changed - normalize for any top-up volume before trending, or the trend will understate the real wear rate.
## Cross-check
Use alongside `heur-lub-0006` (starvation) and `heur-vib-0001`/`heur-vib-0013` (geometric bearing defects) - oil analysis, vibration, and temperature each catch a different stage and type of the same underlying failure, and agreement across two or more of them is much stronger evidence than any one method alone.

---
doc_id: heur-vib-0002
title: Imbalance vs misalignment discrimination
source_type: authored
tags: [vibration, alignment, balancing]
author: Sumedh Bhalerao
date: 2026-07-15
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
High 1x running-speed amplitude (imbalance) vs high 2x with axial components (misalignment).
## Heuristic
Radial 1x dominant and stable with speed-squared scaling suggests imbalance. 2x exceeding 50% of 1x, plus axial vibration above half of radial, suggests coupling misalignment.
## Action window
Imbalance: schedule balancing at next planned stop. Misalignment: correct within 2-4 weeks - it accelerates bearing and seal wear.
## Pitfalls
Soft foot mimics both; check foot bolts with a dial indicator before condemning the coupling.
## Related fault modes
A third common cause - mechanical looseness - produces a different signature again: multiple harmonics (1x-5x+) with a noisy, non-repeatable phase reading and amplitude that varies run to run. If 1x and 2x are both elevated but phase is unstable between samples, suspect looseness before balancing or alignment; see `heur-vib-0014`.
## Cross-check
Resonance near running speed can amplify an otherwise-minor imbalance into an apparently severe reading - a bump test or speed sweep distinguishes "genuinely large imbalance" from "small imbalance near a structural resonance." See `heur-vib-0014`.

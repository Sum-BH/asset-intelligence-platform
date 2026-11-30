---
doc_id: heur-vib-0014
title: Mechanical looseness and resonance discrimination
source_type: authored
tags: [vibration, looseness, resonance]
author: Sumedh Bhalerao
date: 2026-11-30
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Multiple harmonics (1x through 5x or higher) present simultaneously, often with amplitude and phase that are not stable from one measurement to the next - or a single frequency unexpectedly dominating the spectrum far more than imbalance/misalignment alone would explain.
## Heuristic
Looseness: structural looseness (foundation, bolting) tends to produce a broad harmonic series with unstable phase between repeat measurements at the same conditions - if phase at 1x wanders by more than roughly 30 degrees across otherwise-identical measurements, suspect looseness before trusting a balance or alignment reading taken from the same data. Rotating looseness (bearing fit, sleeve wear) tends to show more at 2x-3x with a "flat-topped" or clipped-looking time waveform.
Resonance: if a frequency close to (within ~10-20%) a known or suspected structural natural frequency is present, a small exciting force (minor imbalance, normal gear mesh) can produce a disproportionately large response. A bump test or a slow speed sweep through the suspect frequency, watching amplitude and phase shift (phase shifts ~180 degrees through a true resonance), separates "large response to a small cause" from "genuinely large cause."
## Action window
Looseness: tighten/correct and re-measure immediately - this is a maintenance-practice fix, not a trending problem. Resonance: requires a structural change (stiffening, mass addition, or moving the operating speed away from the natural frequency) rather than balancing or alignment work, which will not resolve it and wastes a maintenance window.
## Pitfalls
Don't balance or align a machine that is actually loose or resonant - both "fixes" will appear to fail, and the real cause gets relabeled as "couldn't be corrected" rather than correctly diagnosed. Always rule out looseness and resonance before escalating an imbalance/misalignment correction that didn't work.
## Cross-check
See `heur-vib-0002` for the baseline imbalance-vs-misalignment heuristic this document extends. If a correction from that document doesn't resolve the symptom, this is the next document to check before re-attempting the same correction.

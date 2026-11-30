---
doc_id: heur-vib-0001
title: Bearing outer-race defects in envelope spectra
source_type: authored
tags: [bearings, vibration, envelope]
author: Sumedh Bhalerao
date: 2026-07-15
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Distinct peaks at BPFO (ball-pass frequency, outer race) and its harmonics in the envelope spectrum, often before any change in overall RMS.
## Heuristic
Compute the envelope spectrum from a band around the bearing resonance (typically 2-6 kHz for medium machines). If BPFO amplitude exceeds 3x its healthy baseline for two consecutive measurements, flag stage-2 bearing damage.
## Action window
Plan replacement within 4-8 weeks of stage-2 confirmation for pumps and fans; sooner under shock loading.
## Pitfalls
Slip makes real frequencies ~1-2% below theoretical. A single high reading after maintenance is often a mounting artifact - confirm on the next sample.
## Related fault modes
Outer-race defects are the easiest BPFO case because the defect's position relative to the load zone is fixed - the peak is stable in amplitude. Inner-race and rolling-element defects behave differently (amplitude-modulated by load zone, cage defects spread energy across many low-level peaks); see `heur-vib-0013` before concluding "no envelope peaks" means "no bearing fault."
## Cross-check
If envelope peaks are present but HF broadband energy is also climbing, check `heur-lub-0006` first - starvation can precede and accelerate geometric defects, and the two causes call for different first actions.

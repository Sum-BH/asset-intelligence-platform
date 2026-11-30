---
doc_id: heur-hyd-0004
title: Hydraulic system contamination heuristics
source_type: authored
tags: [hydraulics, contamination, filtration]
author: Sumedh Bhalerao
date: 2026-07-15
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Rising differential pressure across filters, erratic valve response, elevated particle counts (ISO 4406 codes climbing).
## Heuristic
A two-code jump in any ISO 4406 channel between samples indicates an active wear or ingression event, not measurement noise. Correlate with recent maintenance openings.
## Action window
Two-code jump: resample within one week and inspect breathers/seals. Sustained: flush and root-cause before component failure cascades.
## Pitfalls
Sampling technique dominates variance - always sample from the same live point at operating temperature.
## Related fault modes
A slower, chronic rise (not a sharp jump) in the smallest particle-size channel (>4 micron) with filters still within service life often points to silt lock in proportional/servo valves rather than active wear - valve response gets sluggish before differential pressure alarms trip. Erratic valve response plus a *stable* (not rising) particle count suggests the valve itself is worn, not the fluid.
## Cross-check
Each one-code rise in ISO 4406 roughly doubles particle count and is associated with materially shorter bearing/pump L10 life in published component-manufacturer data (see `std-iso4406-0012`) - treat a sustained two-code jump as a life-reduction event, not just a filter-change trigger.

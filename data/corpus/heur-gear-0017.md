---
doc_id: heur-gear-0017
title: Gear pitting-to-spalling progression staging
source_type: authored
tags: [gearboxes, vibration, spectrum]
author: Sumedh Bhalerao
date: 2026-11-30
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
A gear-mesh sideband family (see `heur-gear-0005`) that is confirmed present and growing - the question is no longer "is there a gear fault" but "how far along is it, and how fast."
## Heuristic
A rough four-stage progression, trended on sideband-to-GMF ratio relative to that gear's own healthy baseline: Stage 1 (early distributed wear/micro-pitting) - ratio under ~2x baseline, sidebands still roughly symmetric. Stage 2 (established pitting) - ratio 2-4x baseline, mild asymmetry appearing, trend rate still gradual (weeks to months between doublings). Stage 3 (spalling onset) - ratio 4-8x baseline, clearly asymmetric, trend rate accelerating (doubling time shortens noticeably run to run). Stage 4 (advanced spalling/tooth risk) - ratio above 8x baseline and/or trend rate still accelerating at Stage 3 levels - treat as a near-term failure risk regardless of the absolute ratio number, since the acceleration itself is the dangerous signal.
## Action window
Stage 1-2: continue monthly trending per `heur-gear-0005`, no schedule change. Stage 3: shorten trending interval to weekly and begin planning a replacement window. Stage 4: plan immediate intervention - do not wait for the next scheduled outage if the gearbox is on a critical path.
## Pitfalls
The ratio thresholds above are a trending heuristic, not a physical law - they describe a typical progression shape, not an exact boundary. A gear can also fail by tooth fracture from a single overload event without ever showing this gradual signature at all; a sudden, large, broadband vibration change with no preceding sideband trend is a different problem (sudden mechanical damage) and should not be staged using this document's gradual model.
## Cross-check
This document only makes sense after `heur-gear-0005` has established that a genuine, trending gear-mesh sideband fault exists - it is a deepening of that diagnosis, not a replacement for it.

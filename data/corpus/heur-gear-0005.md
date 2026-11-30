---
doc_id: heur-gear-0005
title: Gear mesh sidebands as damage indicators
source_type: authored
tags: [gearboxes, vibration, spectrum]
author: Sumedh Bhalerao
date: 2026-07-15
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Sidebands spaced at shaft speed around gear-mesh frequency (GMF) and harmonics.
## Heuristic
Healthy gearboxes show GMF with low, symmetric sidebands. Growing sideband families - especially asymmetric ones - indicate distributed wear or eccentricity; a strong 1x-spaced family around 2xGMF often precedes visible pitting.
## Action window
Trend sideband energy monthly; plan inspection when sideband-to-GMF ratio doubles from baseline.
## Pitfalls
Load changes move GMF amplitude a lot; compare like-for-like load conditions only.
## Related fault modes
Symmetric, slowly-growing sidebands across many harmonics usually mean distributed wear (uniform tooth-profile loss across the gear) - replacement can be planned on a normal cycle. A single large, asymmetric sideband pair growing faster than its neighbors suggests a localized tooth crack, which can progress to tooth loss far faster than distributed wear - treat these as different urgency classes, not one "gear fault" bucket. See `heur-gear-0017` for how to stage crack progression once suspected.
## Cross-check
GMF and its sidebands sit well above shaft-speed harmonics in the spectrum, so a gearbox can show both a gear-mesh fault and an independent imbalance/misalignment fault on the input or output shaft at the same time - check `heur-vib-0002` for the low-frequency end of the same spectrum before attributing everything to the gears.

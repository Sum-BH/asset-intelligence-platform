---
doc_id: heur-thermal-0008
title: Thermal image interpretation for electrical panels
source_type: authored
tags: [thermal, electrical, inspection]
author: Sumedh Bhalerao
date: 2026-07-15
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Localized hotspots on connections, phase imbalance visible as one conductor warmer than siblings.
## Heuristic
Judge by delta-T between like components under similar load, not absolute temperature. Delta-T 5-15 degC: plan repair; 15-40 degC: repair soon; >40 degC: immediate.
## Action window
Per delta-T bands above; always re-scan after torque correction.
## Pitfalls
Emissivity and reflections lie - shiny lugs read cold. Load must exceed ~40% for meaningful comparison.
## Related fault modes
The same delta-T banding applies to motor frames and bearing housings, but the baseline comparison changes: compare a bearing housing against its own trend and against the opposite (non-driven) end of the same motor under the same load, not against an unrelated "sibling" component - motors don't come in matched pairs the way three-phase connections do.
## Cross-check
A hot bearing housing with no corresponding envelope-spectrum peak (`heur-vib-0001`) is more likely a lubrication or cooling problem (`heur-lub-0006`) than a developing geometric defect - thermal imaging catches the temperature consequence, vibration catches the mechanical cause; use both before condemning a bearing on temperature alone.

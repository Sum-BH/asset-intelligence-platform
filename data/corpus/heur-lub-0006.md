---
doc_id: heur-lub-0006
title: Lubrication starvation early signals
source_type: authored
tags: [lubrication, bearings, temperature]
author: Sumedh Bhalerao
date: 2026-07-15
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Slow temperature creep (1-3 degC/week) with rising high-frequency acoustic emission; friction-band energy up while discrete fault frequencies stay flat.
## Heuristic
HF energy rising without envelope peaks usually means lubrication, not bearing geometry. Regrease per schedule and observe: if HF energy drops >50% within a day, the diagnosis was starvation.
## Action window
Immediate regrease trial; if no response, escalate to bearing inspection.
## Pitfalls
Over-greasing causes the same temperature rise - check grease escape paths and quantities.
## Related fault modes
Starvation from a blocked or degraded supply line behaves differently from simple under-greasing: temperature rise is sharper (can exceed 1 degC/hour rather than /week) and a regrease trial will show little or no response if the new grease isn't actually reaching the bearing - check the line, not just the schedule, before escalating to bearing replacement.
## Cross-check
A regrease trial response of 20-50% HF reduction (not the clean >50% in the main heuristic) is ambiguous - pull an oil/grease sample and check for the wear-metal signature in `heur-oil-0015` rather than guessing between "partial starvation" and "early geometric defect."

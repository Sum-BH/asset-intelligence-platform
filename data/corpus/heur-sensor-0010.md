---
doc_id: heur-sensor-0010
title: Accelerometer mounting and validity checks
source_type: authored
tags: [sensors, vibration, data-quality]
author: Sumedh Bhalerao
date: 2026-07-15
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Suspicious spectra: flat noise, missing high frequencies, or ski-slope low-frequency rise.
## Heuristic
Mounting sets the usable bandwidth: stud ~10 kHz, adhesive ~5 kHz, magnet ~2 kHz, handheld ~1 kHz. Ski-slope shape usually means cable or integration artifacts, not machine fault. Validate any new alarm by checking bias voltage and repeating the measurement.
## Action window
Data-quality faults: fix before any diagnostic conclusion is recorded.
## Pitfalls
Temperature transients on magnets cause drift for the first minutes - let readings settle.
## Related fault modes
The same "fix mounting and installation hygiene first" discipline applies beyond accelerometers: a thermocouple reading implausibly flat or implausibly noisy is usually a bad bead contact or an unshielded run near a variable-frequency drive cable, not a real process signal; a pressure transducer reading a step change with no corresponding flow change is often a snubber or isolation-valve issue, not a genuine process event. Rule out the sensor's own installation before trusting what it reports.
## Scope note
This document covers physical mounting and installation checks only - distinguishing a genuinely drifting or degraded sensor from a real process change, once installation is confirmed sound, is a harder signal-processing problem on its own and deliberately out of scope here.

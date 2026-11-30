---
doc_id: heur-vib-0013
title: Inner-race, rolling-element, and cage bearing defects
source_type: authored
tags: [bearings, vibration, envelope]
author: Sumedh Bhalerao
date: 2026-11-30
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Envelope-spectrum peaks at BPFI (inner race), BSF (ball/roller spin frequency), or FTF (cage/fundamental train frequency) rather than BPFO - or no clean discrete peaks at all despite other evidence of a developing bearing fault.
## Heuristic
Inner-race defects are amplitude-modulated by the load zone as the race rotates through it, so BPFI typically shows up with 1x running-speed sidebands around it - a lone BPFI line with no sidebands is unusual and worth double-checking the diagnosis. Rolling-element (ball/roller) defects show at 2xBSF rather than 1xBSF, because a ball defect contacts both races once per revolution. Cage defects are the least diagnosable from envelope spectra alone - FTF is low in frequency and often buried in other low-frequency content; a genuine cage fault more often shows up as erratic amplitude modulation of the other frequencies (BPFO/BPFI "breathing" in and out) than as a clean FTF peak.
## Action window
Inner-race and ball/roller defects: same staged 4-8 week replacement window as outer-race once confirmed on two consecutive samples (see `heur-vib-0001`). Suspected cage defects without a clean discrete signature: shorten the resampling interval rather than waiting for a clean peak that may never appear - erratic modulation of other frequencies is itself the actionable signal.
## Pitfalls
Bearing geometry (number of rolling elements, contact angle) must be known to compute correct frequencies - a generic "typical bearing" frequency table will misidentify the fault type even when it correctly flags that *something* is wrong. When in doubt, flag the abnormality and withhold the specific fault-location claim rather than guess a defect location from a mismatched frequency table.
## Cross-check
See `heur-vib-0001` for the outer-race case and general envelope-spectrum setup (resonance band selection, baseline comparison). This document assumes that setup and covers only the frequency-identification differences.

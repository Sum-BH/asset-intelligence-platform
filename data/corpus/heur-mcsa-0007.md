---
doc_id: heur-mcsa-0007
title: Motor current signature basics for mechanical faults
source_type: authored
tags: [motors, mcsa, electrical]
author: Sumedh Bhalerao
date: 2026-07-15
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Sidebands around line frequency in stator current spectrum.
## Heuristic
Pole-pass sidebands (slip x poles) above -45 dB relative to line frequency indicate rotor-bar issues. Load-oscillation sidebands can also reveal downstream mechanical faults (belts, couplings) without a vibration sensor.
## Action window
Rotor-bar indication: confirm with a second measurement at stable load, then plan repair at next major stop.
## Pitfalls
VFDs pollute the spectrum; measure on the line side or use the drive's own diagnostics.
## Related fault modes
"Pole-pass sidebands" is the entry-level signature; it doesn't distinguish a broken rotor bar from static/dynamic air-gap eccentricity, which both produce sidebands near line frequency but at different, specific offsets and respond differently to load. Treating every pole-pass sideband as "rotor bar" leads to unnecessary teardowns - see `heur-mcsa-0016` before committing to a repair scope.
## Cross-check
Downstream mechanical faults (belt wear, coupling looseness, bearing defects) can modulate motor current at their own characteristic frequencies without any electrical fault in the motor itself - if a current-spectrum finding doesn't line up with a known electrical fault frequency, check the corresponding vibration heuristic (`heur-vib-0001`, `heur-vib-0002`, `heur-gear-0005`) before concluding "motor fault."

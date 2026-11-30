---
doc_id: heur-mcsa-0016
title: Broken rotor bar and air-gap eccentricity signatures
source_type: authored
tags: [motors, mcsa, electrical]
author: Sumedh Bhalerao
date: 2026-11-30
review_status: DRAFT - starter content generated for structure; REWRITE in your own words and experience before publishing
---
## Symptom
Sidebands around line frequency at specific slip-dependent offsets, distinct from the generic "pole-pass sideband" signature in the basic motor-current heuristic.
## Heuristic
Broken rotor bar: produces sidebands at line frequency +/- (2 x slip x line frequency), growing roughly in proportion to the number of broken/cracked bars, and the sideband amplitude *increases* with load (more induced current through the broken bars' neighbors). Static eccentricity (rotor off-center but parallel to stator bore - usually a bearing or frame issue): produces sidebands at line frequency +/- (slip x line frequency / pole-pairs), largely independent of load. Dynamic eccentricity (rotor center orbiting, usually a bent shaft or worn bearing): produces a richer family including shaft-speed-related components mixed into the current spectrum, which is the one case where a current-spectrum finding alone should prompt a vibration check rather than an electrical teardown.
## Action window
Broken rotor bar confirmed and amplitude load-dependent as above: plan a repair at the next major stop unless sideband severity is already high (per manufacturer/industry severity charts) and load is also high, in which case treat as urgent. Suspected dynamic eccentricity: get a vibration measurement before committing to any electrical repair scope - the actual cause may be mechanical.
## Pitfalls
A broken-rotor-bar-shaped sideband pair can also appear transiently under certain unbalanced-supply-voltage conditions - rule out a supply-side voltage imbalance (measure all three line-to-line voltages) before condemning the rotor. The exact offset formulas above assume a stable load and speed during the measurement window; a motor under rapidly varying load will produce a smeared, harder-to-interpret spectrum.
## Cross-check
This document assumes the basic setup and VFD caveat in `heur-mcsa-0007` - read that one first. For the dynamic-eccentricity case specifically, follow through to `heur-vib-0002`/`heur-vib-0014` for the mechanical-side diagnosis.

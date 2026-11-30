# ADR-004: Vision module removal

- **Status:** Accepted
- **Date:** 2026-11-30
- **Deciders:** Sumedh Bhalerao

## Context

An audit of the pre-rebuild codebase found that the vision module
(`modules/m3_vision_inspection`, package `aip-vision`) was not optional or
feature-flagged — it was structurally load-bearing throughout the platform:

- `query_vision` was one of exactly 3 typed agent tools (alongside
  `query_signals` and `query_knowledge`).
- The LangGraph agent state machine hardcoded an **unconditional** edge,
  `signals -> vision -> knowledge -> fuse` — every work order was routed
  through the vision node regardless of whether any visual evidence existed
  or was relevant.
- The MLOps API served a dedicated route, `/vision/findings/{asset_id}`,
  asserted against directly in its own test suite.
- Removing it therefore could not be a matter of deleting the module
  folder — it required edits to the agent graph itself, the agent's tool
  set, the API layer, two test suites, and several notebooks that either
  called these directly or re-executed earlier notebooks' vision-coupled
  definitions inline.

Separately, the platform's own narrowing of scope (fewer modalities, more
depth in signal processing, prognostics, retrieval, and agentic decision
support — the owner's actual 14 years of expertise) made vision the wrong
module to keep carrying, independent of the coupling problem above.

## Options considered

1. **Keep vision, feature-flag it off by default.** Would leave the dead
   code path and the three coupling points (graph edge, tool count, API
   route) in place behind a flag, while the platform's public framing would
   still have to either claim or disclaim a "multimodal" capability it no
   longer meaningfully exercises. Rejected — a flag doesn't fix an
   unconditional graph edge or a route that gets served either way without
   also touching the same files this ADR's decision touches, so it buys
   nothing but a false capability claim.
2. **Keep vision only as a documented future-roadmap item, remove the
   code.** This is the treatment already given to a different, unrelated
   vision dataset (VisA) that was dropped on scope grounds before this
   rebuild — recorded separately, not part of this decision. Conflating
   the two would overstate how "shovel-ready" a vision revival actually is;
   rejected as the framing for *this* ADR, though nothing here forecloses
   a future, separately-scoped vision effort.
3. **Cut the module entirely, now (chosen).** Remove
   `modules/m3_vision_inspection` and every coupling point it created.

## Decision

Delete `modules/m3_vision_inspection` and the `aip-vision` package in full.
Keep the `m3` numbering gap permanently — `m1`, `m2`, `m4`, `m5`, `m6` are
never renumbered, so the gap itself documents that a module was
deliberately removed rather than that the platform always had five.
Concretely, this meant:

- `aip_agents.tools`: remove `VisionResult` and `query_vision`. The agent
  now has exactly **2** typed tools, not 3.
- `aip_agents.graph`: remove the vision node and its edges; the state
  machine is now `signals -> knowledge -> fuse -> approval`.
- `aip_serve.api`: remove the `/vision/findings/{asset_id}` route and its
  import of `query_vision`.
- Both modules' test suites, and every notebook that called these directly
  or re-executed vision-coupled definitions inline, updated accordingly.
- "Multimodal" is dropped from the platform's thesis, README, and any
  future paper — the platform is a time-series and text platform, full
  stop, and the narrowing is framed as a strength, not an omission.

## Consequences

+ The agent's evidence chain is now entirely signal- and knowledge-based,
  which matches `aip_decision_lineage_v1` (ADR-005): its evidence trail
  only ever carries `signal_channels` and `knowledge_chunk_ids`, never a
  vision field, by construction rather than by convention.
+ Removing a structurally load-bearing module surfaces real edits rather
  than a quiet toggle — the coupling is gone, not hidden.
- `NUMBERS.md` loses the 4 measurement rows that were vision-sourced
  (visual anomaly detection, defect detection, thermal hotspots, FOD
  detection) — those capabilities are simply no longer claimed.
- Any governance or business document that referenced vision as a decision
  input (e.g. a decision-rights row distinguishing detector scores from a
  VLM) needs to stay edited to match; this ADR does not itself carry that
  editing work, it records why it was necessary.
- A genuine future vision revival would need to re-derive these same
  coupling points from scratch, deliberately, rather than un-skipping a
  flag — treated here as the right cost for not shipping a false
  capability claim in the meantime.

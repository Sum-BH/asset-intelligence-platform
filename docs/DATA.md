# docs/DATA.md — dataset provenance

`data/` is git-ignored except `data/corpus/` (self-authored, not a third-
party dataset). Nothing here is ever committed as a data file — download
scripts only. Two datasets are used, both locked into this program's
dataset ledger for AIP specifically.

Licenses are recorded exactly as the **primary source** states them, as of
the date checked — never upgraded to a cleaner-sounding label, and never
taken from a mirror (Kaggle, Hugging Face) as authority on terms.

## NASA C-MAPSS (turbofan degradation simulation)

- Primary source: data.nasa.gov, dataset identifier `ff5v-kuh6`
  ("CMAPSS Jet Engine Simulated Data").
- **License field, as literally printed on the record**: `License not
  specified`. Public-domain status is inferred from NASA's general data
  policy, not asserted as an explicit license string on this record — do
  not represent this as a confirmed "public domain" tag in any paper or
  claim.
- Date checked: 2026-11-30.
- Structure: 4 subsets (FD001–FD004), 26 columns per row (unit, cycle, 3
  operational settings, 21 sensors). Training units run to failure; test
  units truncated with true remaining-useful-life supplied separately.
- Known trap for any reported RMSE: the RUL target is typically clipped
  (commonly at 125 or 130 cycles) and the reported number moves
  significantly with the choice. State the cap explicitly next to every
  RUL figure in `NUMBERS.md`. See `docs/LIMITATIONS.md`.

<!-- vocab-exempt:start -->
Citation: A. Saxena, K. Goebel, D. Simon, N. Eklund, "Damage Propagation
Modeling for Aircraft Engine Run-to-Failure Simulation," Proceedings of the
1st International Conference on Prognostics and Health Management (PHM08),
Denver, CO, October 2008.
<!-- vocab-exempt:end -->

## NASA IMS Bearing Run-to-Failure

- Primary source: data.nasa.gov, dataset identifier `brfb-gzcv`
  ("IMS Bearings"), originally from the Center for Intelligent Maintenance
  Systems (IMS), University of Cincinnati.
- **License field, as literally printed on the record**: `other-license-
  specified`; the metadata's license URL points to `usa.gov/government-
  works`. Record this precisely — the page's human-readable label is not a
  plain "public domain" string either.
- Date checked: 2026-11-30.
- Known limitation: only 3 run-to-failure tests exist in this dataset.
  Adequate to demonstrate a health index; not enough for statistical
  claims about generalization. See `docs/LIMITATIONS.md`.
- **Out of scope for this repo (decided 2026-12-13, by the repo owner).** This
  dataset is deliberately **not** consumed by any code here and will not be.
  Bearing run-to-failure work belongs to a separate project. It stays listed in
  this ledger because it was fetched and verified from this checkout and that
  provenance is worth keeping, not because it is pending. Every
  run-to-failure signal in this repo is synthetic and labelled as such. This is
  a scope decision, not a deferral — it has no trigger condition and is not
  waiting on anything.

## Dropped from this repo's registry

`ai4i2020` (AI4I 2020 Predictive Maintenance) was previously registered in
`aip_core.config.DATASETS` but is **not** part of this program's locked
dataset ledger for AIP and was removed (2026-11-30, see `plan.md` §5): its
license is disputed between its UCI listing (CC BY 4.0) and the original
author's own upload (CC BY-NC-SA). Do not re-add it without resolving that
conflict at the primary source first.

## Known discrepancy, resolved

`aip_core.config.DATASETS`'s `cmapss` entry's download URL previously
pointed at `data.nasa.gov/download/nk8v-ckry/...`. Re-verified on
2026-11-30: `nk8v-ckry` is the **PHM 2008 Challenge** record (a related but
distinct competition dataset, licensed "US government works"), not the
run-to-failure dataset this program actually uses. The old
`data.nasa.gov/download/<id>/application%2Fzip` URL pattern itself is also
gone entirely (404s for both dataset identifiers now) — NASA's current
portal serves each dataset's one zip resource via a stable
`data.nasa.gov/docs/legacy/<file>.zip` link that 302-redirects to a
short-lived presigned S3 URL. Fixed `cmapss` to
`https://data.nasa.gov/docs/legacy/CMAPSSData.zip` and `ims_bearings` to
`https://data.nasa.gov/docs/legacy/IMS.zip` (same pattern, confirmed on its
own dataset page). Both verified via live fetch (HTTP 302 to S3, not a
guess); confirmed by an actual successful download in this checkout when
`make data` is run — see `plan.md` §9.

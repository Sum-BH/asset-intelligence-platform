# Experiments needed to support claims.md

All `provenance: not-yet-run`.

| Claim (claims.md #) | What to measure | Where it would run |
|---|---|---|
| 1 | Code-path audit: enumerate every graph edge into the approval node, confirm none bypasses `interrupt_before` | `modules/m5_agentic_orchestration` test suite |
| 2 | Refusal rate vs. retrieval coverage on a held-out eval set | `notebooks/phase2/nb09_retrieval_eval.py`, `nb11_faithfulness_eval.py` |
| 3 | Faithfulness/grounding score on generated reports vs. the corpus — **blocked until the corpus rewrite in plan.md §6 is done**, per `docs/LIMITATIONS.md` | `notebooks/phase2/nb10_report_generator.py`, `nb11` |
| 4 | Promotion-gate behavior under a deliberately worse candidate model | `notebooks/phase5/nb26_registry_promotion.py` |
| 5 | End-to-end timing + schedule feasibility on a realistic work-order batch | `notebooks/phase4/nb21_scheduler.py`, `nb24_end_to_end_demo.py` |

Any comparison between two configurations uses a formal significance test
(not an eyeballed delta) once real numbers exist.

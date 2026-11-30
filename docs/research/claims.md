# Candidate claims

All `provenance: not-yet-run` — none of these are measured yet. Listed as
candidates to test, not conclusions.

1. A structural human-approval gate (compiled into the agent graph, not a
   policy on paper) means no code path reaches "approved" without a human
   decision.
2. Refusal over hallucination is a measured, reportable property of the
   RAG pipeline, not just a design intention — the system declines to
   answer when retrieval coverage is thin rather than inventing guidance.
3. Citation-grounded diagnostic reports carry a faithfulness metric against
   the knowledge base, not just a plausible-sounding summary.
4. Registry promotion is score-gated (refuses candidates that worsen the
   RUL score) and logged, not a manual rubber stamp.
5. Constraint-optimal scheduling runs downstream of human approval, not
   instead of it.

Each claim needs a real measurement before it moves from this file into a
paper draft. See `experiments.md`.

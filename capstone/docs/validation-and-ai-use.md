# Apple-to-Meridian Committee Gate — Validation and AI-Use Record

## Reproducibility and current result

The capstone reads two saved local state contracts and applies a shared,
deterministic gate rule. `capstone/run_committee_gate.py` records the current
base case in `capstone/docs/committee-gate-run.md`: Apple
`defer_not_admitted`, overlay eligibility
`not_eligible_for_overlay_review`, Meridian `blocked`, and final decision
`BLOCKED`. The current action is to defer approval for live decision use.

The test suite under `capstone/tests/` covers contract validation, blocked-gate
behavior, Apple-to-Meridian overlay mapping, the educational simulator, and
the bounded AI output guard. The capstone does not authorize a trade, create a
portfolio allocation, or alter either state contract.

A successful README-only fresh-clone verification is recorded in
`capstone/docs/readme-cold-run.md`. It used an isolated environment, confirmed
the visible dashboard without the AI Challenger, and recorded 20 passing tests
with `GENAI_API_KEY` and `GENAI_MODEL` unavailable.

## Locked changed-input evidence

The qualifying pre-run prediction is
`capstone/docs/locked-overlay-eligibility-probe.md`. It was committed before
execution at `78a89ddbf2118898a6c0f85822d76024f61ab829`; its recorded SHA-256
is `a255f563d32c30029d7a1fb03c69f5dc9a55a1be9d23446fc0731abd0bdaf781`.

The result is `capstone/docs/overlay-eligibility-probe-result.md`. It changed
Apple only in memory from `defer_not_admitted` to `admitted`. The derived
overlay input changed to `eligible_for_overlay_review`, while Meridian stayed
`blocked` and the integrated decision stayed `BLOCKED`. The expected direction
was supported and the source contracts were unchanged.

## AI-use boundary and human review

AI was used to assist with implementation and to provide a bounded, guarded
committee challenge; all analysis, validation, and decisions are my own.

The AI Committee Challenger is button-gated and receives only fixed
saved-contract facts. Its output must pass a strict JSON/schema, allowed-value,
numeric-character, prohibited-language, and risk-to-evidence mapping guard
before it is displayed. It cannot change contracts, recommend a trade, create
an allocation, or make the committee decision.

The accepted review in `capstone/docs/ai-challenge-review.md` identified
incomplete Apple admission evidence. I accepted that concern but corrected the
classification of date alignment: it is a cross-component interface risk
because Apple’s evidence dates and Meridian’s decision dates are not aligned.
The prompt, guard rules, human-review requirement, and run record are in
`capstone/docs/ai-component-protocol.md`.

## Evidence limits

The capstone retains Apple’s unresolved FCFF, cash-treatment, and valuation
bridge issues; its multiple-date warning; Meridian’s undefined 10% loss-rule
definition; and the saved portfolio data’s point-in-time/provenance limits.
The evidence graph, interface audit, and three-item failure budget are at
`capstone/docs/evidence-graph.md`, `capstone/docs/interface-audit.md`, and
`capstone/docs/failure-budget.md`.

This is an educational financial-analysis system, not investment advice or
authorization to trade.

# Apple-to-Meridian Committee Gate

AI was used to assist with implementation and to provide a bounded, guarded
committee challenge; all analysis, validation, and decisions are my own.

This is an educational financial-analysis system, not investment advice or
authorization to trade.

## Purpose

This capstone skeleton connects existing coursework evidence through one
one-way committee workflow:

```text
Apple corporate-finance evidence
  → AAPL admission status
  → Meridian portfolio-governance status
  → integrated committee decision
```

It is a decision-governance interface, not a combined valuation or a trading
system. It does not modify Project 1 or Project 2 evidence.

## Current integrated decision

**Defer approval for live decision use.**

Apple's current documented conclusion is **Watch/Defer**. AAPL is therefore
not admitted as a single-stock candidate. Meridian's current documented
conclusion is **Do not allocate or rebalance yet**. Its active ETF universe is
SGOV, VGIT, VCIT, and VTI; AAPL is not in that universe and no AAPL portfolio
weight is claimed.

The Apple gate remains blocked by unresolved valuation-date alignment,
cash-treatment, and related valuation limitations. The Meridian gate remains
blocked by the undefined 10% calendar-year loss-rule convention and the
downside stress test, which produced no qualifying portfolio.

## Evidence contract

[`data/aapl-admission-state.json`](data/aapl-admission-state.json) is the
initial one-way handoff. It records the AAPL admission status, source paths,
limitations, and date-status warning. It does not create a normalized Apple
effective date because the underlying Apple sources use multiple dates.

[`docs/decision-memo.md`](docs/decision-memo.md) records the integrated
committee decision and reversal conditions.

## Reversal conditions

Reconsider AAPL admission only when the Apple record has a reconciled FCFF
build and cash policy, a documented share-count and valuation-date convention,
and a supported Services-downside case. Reconsider Meridian approval only
when the CIO defines the 10% calendar-year loss rule and a repeatable downside
test produces a qualifying portfolio without loosening constraints, with data
provenance confirmed.

This is coursework documentation, not investment advice or authorization for
a real trade.

## Local run and capstone integration

The intended user is the committee deciding whether the saved Apple admission
and Meridian governance records support live-decision approval. From the
repository root, run the local dashboard with:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r capstone/requirements.txt
streamlit run capstone/app.py
```

The deterministic snapshot runner is `python3 -B capstone/run_committee_gate.py`.
The app uses local contracts, not live market data or portfolio optimization.
The optional AI Committee Challenger runs only after a user presses its button.

The capstone reuses Apple corporate-finance evidence and Watch/Defer admission
work from Project 1, and Meridian governance, downside-stress, and
point-in-time evidence from Project 2. The repair is the explicit one-way
handoff: Apple corporate-finance evidence → AAPL admission / overlay
eligibility → Meridian governance → integrated committee decision. It passes
an overlay-review status without adding AAPL to Meridian’s ETF optimizer.

## Validation, evidence, and limits

The deterministic runner records Apple `defer_not_admitted`, overlay
eligibility `not_eligible_for_overlay_review`, Meridian `blocked`, and an
integrated `BLOCKED` decision. AAPL has no portfolio weight because it is
outside Meridian’s active SGOV/VGIT/VCIT/VTI ETF universe; this is not a 0%
allocation.

The qualifying locked prediction is
`capstone/docs/locked-overlay-eligibility-probe.md`, committed before execution
at `78a89ddbf2118898a6c0f85822d76024f61ab829`, with SHA-256
`a255f563d32c30029d7a1fb03c69f5dc9a55a1be9d23446fc0731abd0bdaf781`.
Its result is in `capstone/docs/overlay-eligibility-probe-result.md`: changing
Apple only in memory to `admitted` made overlay eligibility
`eligible_for_overlay_review`, but the final decision remained `BLOCKED`
because Meridian remained blocked. Expected direction was supported and source
contracts were unchanged.

The optional AI Committee Challenger is button-gated, receives only fixed
saved-contract facts, and strictly validates output before display. It cannot
change contracts, recommend a trade, create an allocation, or make the
committee decision. Its accepted review identified incomplete Apple admission
evidence; I accepted that concern and corrected date alignment to a
cross-component interface risk. See `capstone/docs/ai-component-protocol.md`
and `capstone/docs/ai-challenge-review.md`.

For detailed support, see `capstone/docs/evidence-graph.md`,
`capstone/docs/interface-audit.md`, `capstone/docs/failure-budget.md`,
`capstone/docs/committee-gate-run.md`, the two state contracts in
`capstone/data/`, `capstone/docs/validation-and-ai-use.md`, and the successful
fresh-clone verification at `capstone/docs/readme-cold-run.md`.

Known limits remain Apple’s unreconciled FCFF/cash treatment and valuation-date
mismatch, Meridian’s undefined 10% loss-rule definition, and the saved
portfolio data’s point-in-time/provenance limits. Renewed review requires the
Apple FCFF/cash/date repairs and Meridian loss-rule, qualifying stress, and
provenance requirements described in the decision memo and failure budget.

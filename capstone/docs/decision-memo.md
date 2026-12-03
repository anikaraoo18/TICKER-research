# Apple-to-Meridian Committee Gate — Decision Memo

AI was used to assist with implementation and to provide a bounded, guarded
committee challenge; all analysis, validation, and decisions are my own.

This is an educational financial-analysis system, not investment advice or
authorization to trade.

## Recommendation

**Defer approval for live decision use.** This is a coursework governance
decision, not investment advice or authorization for a trade.

## One-way decision flow

```text
Apple corporate-finance evidence
  → AAPL admission status: defer / not admitted
  → Meridian portfolio-governance status: separately deferred
  → Integrated decision: defer approval for live decision use
```

## Apple admission gate

The existing Apple conclusion is **Watch/Defer**. AAPL is not admitted as a
single-stock candidate. This does not assign AAPL a portfolio weight: AAPL is
not part of Meridian's active SGOV/VGIT/VCIT/VTI ETF universe.

The gate remains blocked because the existing FCFF work uses a CFO-less-capex
proxy rather than fully reconciled FCFF; cash classification, the
enterprise-to-equity bridge, and diluted-share convention need further
support; and Apple valuation evidence uses multiple dates rather than one
aligned date convention. A documented Services-downside case is also absent.

## Meridian governance gate

Meridian's existing committee conclusion is **Do not allocate or rebalance
yet**. Its base case may be mechanically qualifying, but the 10% calendar-year
loss-rule definition is unresolved. In the documented downside stress test, no
candidate met the 6.50% net-return and 3.00% reserve requirements; the stated
stop condition was to not allocate and escalate for CIO guidance.

## Reversal conditions

The committee may reconsider the Apple admission gate only after all of the
following are documented:

- A reconciled FCFF build and defensible cash-treatment policy.
- A stated diluted-share convention and a common valuation-date convention.
- A supported Services-downside case that is incorporated into the decision.

The committee may reconsider the Meridian governance gate only after all of
the following are documented:

- A written CIO definition of the 10% calendar-year loss rule.
- A repeatable downside stress result that produces a qualifying portfolio
  without loosening constraints.
- Confirmation of the portfolio data's provenance.

Until then, AAPL remains outside the single-stock admission path and the ETF
policy decision remains separately deferred.

## Evidence references

- `docs/decision-memo.md`
- `AAPL-research/lab-12/aapl_lab12_review.md`
- `project-2-submission/docs/decision-memo.md`
- `project-2-submission/docs/stress-test-execution-result.md`
- `project-2-submission/docs/point-in-time-data-card.md`

## Capstone-integrated state and validation

The intended committee question is whether Apple admission and Meridian
governance together support live-decision approval. The current base case is
Apple `defer_not_admitted`, overlay eligibility
`not_eligible_for_overlay_review`, Meridian `blocked`, and integrated decision
`BLOCKED`. The action is to defer approval for live decision use.

Apple evidence is passed one way into Meridian as a single-stock overlay
eligibility input. It does not add AAPL to the active SGOV/VGIT/VCIT/VTI ETF
universe, so AAPL has no portfolio weight; this is not a 0% allocation.

The capstone reuses Project 1 Apple admission evidence and Project 2 Meridian
governance, stress, and point-in-time evidence. Its repair is the explicit
Apple admission → overlay eligibility → Meridian governance handoff, while
keeping Meridian’s loss-rule gate separate.

The qualifying changed-input record is
`capstone/docs/locked-overlay-eligibility-probe.md`, committed before execution
at `78a89ddbf2118898a6c0f85822d76024f61ab829`, with SHA-256
`a255f563d32c30029d7a1fb03c69f5dc9a55a1be9d23446fc0731abd0bdaf781`.
The result in `capstone/docs/overlay-eligibility-probe-result.md` changed Apple
only in memory to `admitted`; overlay eligibility became
`eligible_for_overlay_review`, but Meridian remained `blocked` and the final
decision remained `BLOCKED`. Expected direction was supported and source
contracts were unchanged.

The optional AI Committee Challenger is button-gated and receives only fixed
saved-contract facts. Its output is strictly validated before display and it
cannot change contracts, recommend a trade, create an allocation, or make the
committee decision. The accepted review identified incomplete Apple admission
evidence. I accepted that concern but corrected date alignment to a
cross-component interface risk. See `capstone/docs/ai-component-protocol.md`
and `capstone/docs/ai-challenge-review.md`.

The detailed evidence trace, interface audit, failure budget, and deterministic
runner report are `capstone/docs/evidence-graph.md`,
`capstone/docs/interface-audit.md`, `capstone/docs/failure-budget.md`, and
`capstone/docs/committee-gate-run.md`. The state contracts are
`capstone/data/aapl-admission-state.json` and
`capstone/data/meridian-governance-state.json`.

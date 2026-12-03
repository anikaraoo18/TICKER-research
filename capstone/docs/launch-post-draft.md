# Launch Post Draft — Apple-to-Meridian Committee Gate

AI was used to assist with implementation and to provide a bounded, guarded
committee challenge; all analysis, validation, and decisions are my own.

This is an educational financial-analysis system, not investment advice or
authorization to trade.

I built Apple-to-Meridian Committee Gate as a local evidence dashboard for a
committee reviewing a one-way handoff: Apple corporate-finance evidence →
AAPL admission and overlay eligibility → Meridian governance → integrated
committee decision.

Its current result is intentionally blocked. Apple is `defer_not_admitted`,
the overlay input is `not_eligible_for_overlay_review`, Meridian is `blocked`,
and the action is to defer approval for live decision use. AAPL is outside
Meridian’s active SGOV/VGIT/VCIT/VTI ETF universe, so this does not represent a
0% allocation or any portfolio weight.

My main takeaway is that a blocked decision can be more responsible than
forcing an allocation. The dashboard makes the remaining controls visible:
Apple’s FCFF, cash-treatment, and date work need completion, while Meridian
still needs a defined loss rule, a qualifying downside result, and provenance
confirmation.

The capstone records a deterministic changed-input check: admitting Apple in
memory changed overlay eligibility to `eligible_for_overlay_review`, but the
final result stayed `BLOCKED` because Meridian remained blocked. An optional
AI Committee Challenger can raise one bounded evidence question for human
review; it cannot change contracts or make the committee decision.

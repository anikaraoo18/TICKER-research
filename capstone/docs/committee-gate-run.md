# Apple-to-Meridian Committee Gate — Reproducible Run Snapshot

This generated snapshot reads only the two local state contracts listed below. It does not authorize a live trade, allocation, or rebalance.

## Inputs

- Apple contract: `capstone/data/aapl-admission-state.json`
- Apple SHA-256: `e3310e3f448979eb0dd008a9c00c34a0fa0af19374a1edd2091b3da2d779cbd8`
- Meridian contract: `capstone/data/meridian-governance-state.json`
- Meridian SHA-256: `5116c7aef2b8800ade27e7d38dea8613369a38b05362325ef217734ff1d6fd32`

## Deterministic gate result

- Apple admission status: **defer_not_admitted**
- Meridian single-stock overlay eligibility received from Apple: **not_eligible_for_overlay_review**
- Meridian governance status: **blocked**
- Integrated committee decision: **BLOCKED**
- Interface/date-alignment risk remains: **YES**
- Rule: approval for live decision use requires both gates to pass.

This is an education-only reproducibility record, not investment advice or authorization for a live trade.

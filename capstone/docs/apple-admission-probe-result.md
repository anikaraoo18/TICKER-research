# Apple Admission Probe — Execution Result

**Execution timestamp:** 2026-12-01 03:44:30 PM EST (America/Indiana/Indianapolis)

## Locked-record integrity

- SHA-256 before execution: `6eb5fe3b425329b71b52f2a49a6dd4953ab2ce331da93c136a789b11bc1aacdf`
- SHA-256 after execution: `6eb5fe3b425329b71b52f2a49a6dd4953ab2ce331da93c136a789b11bc1aacdf`
- Result: unchanged.

## Changed input and controls

- Apple status, old: `defer_not_admitted`
- Apple status, temporary in-memory copy only: `admitted`
- Meridian status, unchanged: `blocked`
- Meridian contract, date-alignment/interface-risk status, source evidence, and approval rule were held fixed.

## Result

- Baseline integrated decision: `BLOCKED`
- Changed-input integrated decision: `BLOCKED`
- Expected result: `BLOCKED`
- Actual result: `BLOCKED`
- Expected direction supported: `YES`

## Diagnosis

Resolving Apple alone did not overcome Meridian’s independent governance block. The Meridian status remained `blocked`, so the both-gates approval rule continued to produce `BLOCKED`.

## Boundary

No live trade, allocation, or source contract was authorized or changed. This probe used only a temporary in-memory Apple-contract copy and does not modify the Streamlit app or source evidence.

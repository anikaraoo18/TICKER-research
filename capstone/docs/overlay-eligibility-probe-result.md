# Overlay Eligibility Probe — Execution Result

**Execution timestamp:** 2026-12-02 02:56:14 PM EST (America/Indiana/Indianapolis)

## Prediction-record integrity

- Prediction record: `capstone/docs/locked-overlay-eligibility-probe.md`
- Immutable commit: `78a89ddbf2118898a6c0f85822d76024f61ab829`
- Committed baseline SHA-256: `a255f563d32c30029d7a1fb03c69f5dc9a55a1be9d23446fc0731abd0bdaf781`
- SHA-256 before execution: `a255f563d32c30029d7a1fb03c69f5dc9a55a1be9d23446fc0731abd0bdaf781`
- SHA-256 after execution: `a255f563d32c30029d7a1fb03c69f5dc9a55a1be9d23446fc0731abd0bdaf781`
- Integrity result: unchanged.

## Baseline and isolated changed input

- Apple admission status: `defer_not_admitted` → `admitted` (temporary in-memory copy only)
- Overlay eligibility: `not_eligible_for_overlay_review` → `eligible_for_overlay_review`
- Meridian status, unchanged: `blocked`
- Baseline integrated decision: `BLOCKED`
- Changed-input integrated decision: `BLOCKED`

## Expected versus actual direction

- Expected overlay eligibility: `eligible_for_overlay_review`; actual: `eligible_for_overlay_review`.
- Expected final decision: `BLOCKED`; actual: `BLOCKED`.
- Decision effect: no change — the integrated decision remained `BLOCKED`.

## Diagnosis

The input transfer worked, but Meridian’s independent governance block still controlled the final result.

## Boundary

No live trade, allocation, or source contract was authorized or changed. The Apple status change existed only in memory; the Streamlit app and source evidence were not modified.

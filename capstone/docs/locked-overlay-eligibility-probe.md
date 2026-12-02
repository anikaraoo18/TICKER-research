# Locked Overlay Eligibility Probe — Pre-Run Record

**Locked timestamp:** 2026-12-01 04:03:00 PM EST (America/Indiana/Indianapolis)

This record was written and locked before execution of the overlay-eligibility
probe.

## Human-authored prediction

> 1. The overlay-eligibility input would change to `eligible_for_overlay_review`.
> 2. The final committee decision would still be `BLOCKED`.
>
> Reason: Apple could be considered for overlay review, but Meridian’s separate governance gate would still be blocked.

## Baseline

- Apple admission status: `defer_not_admitted`
- Overlay eligibility: `not_eligible_for_overlay_review`
- Meridian status: `blocked`
- Final decision: `BLOCKED`

## Isolated changed input

In a temporary in-memory copy only, change Apple admission status from
`defer_not_admitted` to `admitted`.

## Controls held fixed

- Meridian status and contract.
- Active SGOV/VGIT/VCIT/VTI ETF universe.
- 10% loss-rule status.
- Date-alignment warning.
- Source evidence.
- Approval rule: approval for live decision use requires both gates to pass.

## Expected result

- Changed overlay eligibility: `eligible_for_overlay_review`
- Final decision: still `BLOCKED`

## Boundary

This is a pre-run record. No results, output, or post-run conclusion may
appear in this record.

## AI-use disclosure

The student supplied the prediction and reasoning; AI formatted the record
only.

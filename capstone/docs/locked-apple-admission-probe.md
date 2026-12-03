# Locked Apple Admission Probe — Pre-Run Record

**Locked timestamp:** 2026-12-01 03:42:00 PM EST (America/Indiana/Indianapolis)

This record was written and locked before execution of the changed-input probe.

## Human prediction

> It would stay blocked. Resolving Apple’s admission gate would make AAPL eligible for renewed committee review, but Meridian’s independent governance gate would still fail: the 10% loss-rule definition remains unresolved and the downside stress test has no qualifying portfolio. The system requires both gates to pass before live-decision approval can resume.

## Baseline

- Apple status: `defer_not_admitted`
- Meridian status: `blocked`
- Integrated decision: `BLOCKED`

## One changed input to test

In a temporary in-memory copy only, change Apple from `defer_not_admitted` to
`admitted`.

## Controls held fixed

- Meridian contract and status.
- Date-alignment/interface-risk status.
- All source evidence.
- The approval rule: approval for live decision use requires both gates to pass.

## Expected result

The integrated decision remains `BLOCKED`.

## Boundary

This is a pre-run record. No results, code output, or post-run conclusions may
appear in this record.

## AI-use disclosure

The student supplied the prediction and reasoning; AI was used only to format
the record.

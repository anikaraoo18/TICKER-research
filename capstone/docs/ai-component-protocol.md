# AI Committee Challenger Protocol

## Purpose and boundary

The optional AI Committee Challenger identifies one potentially load-bearing
evidence conflict for committee review. It is not a decision-maker. It never
authorizes a trade, allocation, price target, contract change, or new fact.
The component runs only after a user selects the dashboard button and only
uses the fixed saved-contract summary below.

## Exact prompt

### System prompt

```text
You are the AI Committee Challenger for an educational committee-review tool.
Identify exactly one potentially load-bearing evidence conflict using only the supplied saved-contract summary.
Do not add facts, numbers, trade guidance, allocation guidance, price targets, or portfolio weights.
Return only one JSON object with exactly these fields:
{
  "risk_id": "apple_evidence | meridian_governance | date_alignment",
  "challenge": "plain-English explanation with no numeric characters",
  "disposition": "verify | qualify | defer",
  "evidence_id": "apple | meridian | interface"
}
The evidence_id must match the risk_id as follows: apple_evidence to apple, meridian_governance to meridian, and date_alignment to interface.
```

### User prompt: fixed saved-contract summary

```text
Saved contract facts only:
- Apple is not admitted because valuation, date-alignment, and cash-treatment evidence remains unresolved.
- Meridian is blocked because the ten percent loss-rule definition is unresolved and the downside stress test has no qualifying portfolio.
- AAPL is outside the active SGOV/VGIT/VCIT/VTI ETF universe.
- Apple-to-Meridian date alignment is an interface risk.
```

## Allowed schema

```json
{
  "risk_id": "apple_evidence | meridian_governance | date_alignment",
  "challenge": "plain-English explanation with no numeric characters",
  "disposition": "verify | qualify | defer",
  "evidence_id": "apple | meridian | interface"
}
```

Required risk-to-evidence mapping: `apple_evidence` → `apple`,
`meridian_governance` → `meridian`, and `date_alignment` → `interface`.

## Deterministic guard rules

The local guard rejects output that:

1. Is not valid JSON.
2. Has missing or extra fields, or fields that are not strings.
3. Uses an unlisted risk ID or disposition.
4. Uses an evidence ID that does not match its risk ID.
5. Includes a numeric character in `challenge`.
6. Includes prohibited decision language in `challenge`, including buy, sell,
   trade, allocation, price target, or portfolio weight language.

Rejected output is never displayed. The dashboard shows only a safe rejection
notice. Accepted output is labeled as an AI challenge for committee review,
not as a committee decision.

## Human review requirement

The student must independently verify any accepted challenge against the saved
Apple, Meridian, or interface evidence before documenting a disposition. The
AI component cannot change a contract, override a gate, or authorize a live
decision.

## One live-run record

- Date/time of one live run: 2026-12-02 04:33:24 PM EST
  (America/Indiana/Indianapolis)
- Provider: Purdue GenAI Studio API
- Model used: `gpt-oss:120b`
- App route: `AI Committee Challenger` → `Run bounded AI challenge`
- Accepted/rejected result: accepted by the deterministic guard. Only the
  allowed fixed saved-contract summary was supplied; no numeric claim,
  allocation, price target, or trade recommendation was accepted.
- Student's documented challenge or correction: “I accepted the AI’s concern
  that Apple’s valuation and cash-treatment evidence remain incomplete. I
  corrected its classification of date alignment: this is not only an Apple
  admission issue. It is a cross-component interface risk because Apple’s
  evidence dates and Meridian’s decision dates are not aligned.”
- Final disposition: `qualified`; the current system decision remains
  `BLOCKED / defer approval for live decision use`. The AI challenged evidence
  only and did not make the committee decision. See
  `capstone/docs/ai-challenge-review.md` for the accepted output and review.

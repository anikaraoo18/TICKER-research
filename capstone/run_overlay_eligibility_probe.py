"""Execute the committed, in-memory overlay-eligibility changed-input probe."""

from __future__ import annotations

import copy
import hashlib
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from capstone.gate_logic import (  # noqa: E402
    APPLE_REQUIRED_FIELDS,
    MERIDIAN_REQUIRED_FIELDS,
    derive_overlay_eligibility,
    load_contract,
    system_approval,
)


CAPSTONE_DIR = REPOSITORY_ROOT / "capstone"
APPLE_CONTRACT = CAPSTONE_DIR / "data" / "aapl-admission-state.json"
MERIDIAN_CONTRACT = CAPSTONE_DIR / "data" / "meridian-governance-state.json"
PREDICTION_RECORD = CAPSTONE_DIR / "docs" / "locked-overlay-eligibility-probe.md"
RESULT_RECORD = CAPSTONE_DIR / "docs" / "overlay-eligibility-probe-result.md"
COMMITTED_PREDICTION_SHA = "a255f563d32c30029d7a1fb03c69f5dc9a55a1be9d23446fc0731abd0bdaf781"
PREDICTION_COMMIT = "78a89ddbf2118898a6c0f85822d76024f61ab829"


def sha256(path: Path) -> str:
    """Return a SHA-256 hash without modifying the file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_result(
    prediction_hash_before: str,
    prediction_hash_after: str,
    apple_before: str,
    apple_after: str,
    overlay_before: str,
    overlay_after: str,
    meridian_status: str,
    baseline_decision: str,
    changed_decision: str,
) -> str:
    """Build the execution record after all in-memory assertions pass."""
    timestamp = datetime.now(ZoneInfo("America/Indiana/Indianapolis")).strftime(
        "%Y-%m-%d %I:%M:%S %p %Z"
    )
    return "\n".join(
        [
            "# Overlay Eligibility Probe — Execution Result",
            "",
            f"**Execution timestamp:** {timestamp} (America/Indiana/Indianapolis)",
            "",
            "## Prediction-record integrity",
            "",
            f"- Prediction record: `capstone/docs/locked-overlay-eligibility-probe.md`",
            f"- Immutable commit: `{PREDICTION_COMMIT}`",
            f"- Committed baseline SHA-256: `{COMMITTED_PREDICTION_SHA}`",
            f"- SHA-256 before execution: `{prediction_hash_before}`",
            f"- SHA-256 after execution: `{prediction_hash_after}`",
            "- Integrity result: unchanged.",
            "",
            "## Baseline and isolated changed input",
            "",
            f"- Apple admission status: `{apple_before}` → `{apple_after}` (temporary in-memory copy only)",
            f"- Overlay eligibility: `{overlay_before}` → `{overlay_after}`",
            f"- Meridian status, unchanged: `{meridian_status}`",
            f"- Baseline integrated decision: `{baseline_decision}`",
            f"- Changed-input integrated decision: `{changed_decision}`",
            "",
            "## Expected versus actual direction",
            "",
            "- Expected overlay eligibility: `eligible_for_overlay_review`; actual: `eligible_for_overlay_review`.",
            "- Expected final decision: `BLOCKED`; actual: `BLOCKED`.",
            "- Decision effect: no change — the integrated decision remained `BLOCKED`.",
            "",
            "## Diagnosis",
            "",
            "The input transfer worked, but Meridian’s independent governance block still controlled the final result.",
            "",
            "## Boundary",
            "",
            "No live trade, allocation, or source contract was authorized or changed. The Apple status change existed only in memory; the Streamlit app and source evidence were not modified.",
        ]
    ) + "\n"


def main() -> None:
    prediction_hash_before = sha256(PREDICTION_RECORD)
    assert prediction_hash_before == COMMITTED_PREDICTION_SHA, "Prediction-record hash differs from committed baseline"

    apple = load_contract(APPLE_CONTRACT, APPLE_REQUIRED_FIELDS, "Apple")
    meridian = load_contract(MERIDIAN_CONTRACT, MERIDIAN_REQUIRED_FIELDS, "Meridian")
    apple_before = apple["admission_status"]
    overlay_before = derive_overlay_eligibility(apple)
    baseline_decision = system_approval(apple, meridian)

    changed_apple = copy.deepcopy(apple)
    changed_apple["admission_status"] = "admitted"
    apple_after = changed_apple["admission_status"]
    overlay_after = derive_overlay_eligibility(changed_apple)
    changed_decision = system_approval(changed_apple, meridian)
    prediction_hash_after = sha256(PREDICTION_RECORD)

    assert apple_before == "defer_not_admitted", f"Unexpected saved Apple status: {apple_before}"
    assert overlay_before == "not_eligible_for_overlay_review", f"Unexpected saved overlay value: {overlay_before}"
    assert meridian["governance_status"] == "blocked", "Meridian must remain blocked"
    assert baseline_decision == "BLOCKED", f"Unexpected baseline decision: {baseline_decision}"
    assert apple_after == "admitted", f"Unexpected changed Apple status: {apple_after}"
    assert overlay_after == "eligible_for_overlay_review", f"Unexpected changed overlay value: {overlay_after}"
    assert changed_decision == "BLOCKED", f"Unexpected changed decision: {changed_decision}"
    assert prediction_hash_after == prediction_hash_before, "Prediction record changed during execution"

    print("OVERLAY_ELIGIBILITY_PROBE")
    print(f"Apple admission status: {apple_before} -> {apple_after} (in memory only)")
    print(f"Overlay eligibility: {overlay_before} -> {overlay_after}")
    print(f"Meridian status (unchanged): {meridian['governance_status']}")
    print(f"Integrated decision: {baseline_decision} -> {changed_decision}")
    print("Expected direction supported: YES")
    print(f"Prediction-record SHA-256 before: {prediction_hash_before}")
    print(f"Prediction-record SHA-256 after: {prediction_hash_after}")

    RESULT_RECORD.write_text(
        build_result(
            prediction_hash_before,
            prediction_hash_after,
            apple_before,
            apple_after,
            overlay_before,
            overlay_after,
            meridian["governance_status"],
            baseline_decision,
            changed_decision,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

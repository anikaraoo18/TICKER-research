"""Isolated, in-memory Apple-admission changed-input probe."""

from __future__ import annotations

import copy
import hashlib
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from gate_logic import (
    APPLE_REQUIRED_FIELDS,
    MERIDIAN_REQUIRED_FIELDS,
    load_contract,
    system_approval,
)


REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
CAPSTONE_DIR = REPOSITORY_ROOT / "capstone"
APPLE_CONTRACT = CAPSTONE_DIR / "data" / "aapl-admission-state.json"
MERIDIAN_CONTRACT = CAPSTONE_DIR / "data" / "meridian-governance-state.json"
LOCKED_RECORD = CAPSTONE_DIR / "docs" / "locked-apple-admission-probe.md"
RESULT_RECORD = CAPSTONE_DIR / "docs" / "apple-admission-probe-result.md"


def sha256(path: Path) -> str:
    """Return a SHA-256 digest without modifying the source file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_result(
    locked_hash_before: str,
    locked_hash_after: str,
    old_apple_status: str,
    new_apple_status: str,
    meridian_status: str,
    baseline_decision: str,
    changed_decision: str,
) -> str:
    """Build the readable record for this already-executed in-memory probe."""
    expected = "BLOCKED"
    direction_supported = changed_decision == expected
    timestamp = datetime.now(ZoneInfo("America/Indiana/Indianapolis")).strftime(
        "%Y-%m-%d %I:%M:%S %p %Z"
    )
    return "\n".join(
        [
            "# Apple Admission Probe — Execution Result",
            "",
            f"**Execution timestamp:** {timestamp} (America/Indiana/Indianapolis)",
            "",
            "## Locked-record integrity",
            "",
            f"- SHA-256 before execution: `{locked_hash_before}`",
            f"- SHA-256 after execution: `{locked_hash_after}`",
            "- Result: unchanged.",
            "",
            "## Changed input and controls",
            "",
            f"- Apple status, old: `{old_apple_status}`",
            f"- Apple status, temporary in-memory copy only: `{new_apple_status}`",
            f"- Meridian status, unchanged: `{meridian_status}`",
            "- Meridian contract, date-alignment/interface-risk status, source evidence, and approval rule were held fixed.",
            "",
            "## Result",
            "",
            f"- Baseline integrated decision: `{baseline_decision}`",
            f"- Changed-input integrated decision: `{changed_decision}`",
            f"- Expected result: `{expected}`",
            f"- Actual result: `{changed_decision}`",
            f"- Expected direction supported: `{'YES' if direction_supported else 'NO'}`",
            "",
            "## Diagnosis",
            "",
            "Resolving Apple alone did not overcome Meridian’s independent governance block. The Meridian status remained `blocked`, so the both-gates approval rule continued to produce `BLOCKED`.",
            "",
            "## Boundary",
            "",
            "No live trade, allocation, or source contract was authorized or changed. This probe used only a temporary in-memory Apple-contract copy and does not modify the Streamlit app or source evidence.",
        ]
    ) + "\n"


def main() -> None:
    locked_hash_before = sha256(LOCKED_RECORD)
    apple = load_contract(APPLE_CONTRACT, APPLE_REQUIRED_FIELDS, "Apple")
    meridian = load_contract(MERIDIAN_CONTRACT, MERIDIAN_REQUIRED_FIELDS, "Meridian")

    baseline_decision = system_approval(apple, meridian)
    changed_apple = copy.deepcopy(apple)
    old_apple_status = changed_apple["admission_status"]
    changed_apple["admission_status"] = "admitted"
    changed_decision = system_approval(changed_apple, meridian)
    locked_hash_after = sha256(LOCKED_RECORD)

    assert baseline_decision == "BLOCKED", f"Expected BLOCKED baseline, got {baseline_decision}"
    assert changed_decision == "BLOCKED", f"Expected BLOCKED changed case, got {changed_decision}"
    assert locked_hash_before == locked_hash_after, "Locked prediction record changed during execution"

    print("APPLE_ADMISSION_PROBE")
    print(f"Baseline Apple status: {apple['admission_status']}")
    print(f"Changed Apple status (in memory only): {changed_apple['admission_status']}")
    print(f"Meridian status (unchanged): {meridian['governance_status']}")
    print(f"Baseline integrated decision: {baseline_decision}")
    print(f"Changed-input integrated decision: {changed_decision}")
    print("Expected direction supported: YES")
    print(f"Locked-record SHA-256 before: {locked_hash_before}")
    print(f"Locked-record SHA-256 after: {locked_hash_after}")

    RESULT_RECORD.write_text(
        build_result(
            locked_hash_before,
            locked_hash_after,
            old_apple_status,
            changed_apple["admission_status"],
            meridian["governance_status"],
            baseline_decision,
            changed_decision,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

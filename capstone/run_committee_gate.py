"""Reproducible, local runner for the Apple-to-Meridian Committee Gate."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

from gate_logic import (
    APPLE_REQUIRED_FIELDS,
    MERIDIAN_REQUIRED_FIELDS,
    derive_overlay_eligibility,
    load_contract,
    system_approval,
)


BASE_DIR = Path(__file__).resolve().parent
APPLE_CONTRACT = BASE_DIR / "data" / "aapl-admission-state.json"
MERIDIAN_CONTRACT = BASE_DIR / "data" / "meridian-governance-state.json"
REPORT_PATH = BASE_DIR / "docs" / "committee-gate-run.md"


def file_hash(path: Path) -> str:
    """Return the SHA-256 digest of an input contract."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def interface_risk_remains(apple: dict) -> bool:
    """Return the contract's explicit Apple date-alignment risk state."""
    return apple["date_status"]["status"] == "multiple_source_dates_no_normalized_date"


def build_report() -> str:
    """Read both permitted contracts and build a readable run snapshot."""
    apple = load_contract(APPLE_CONTRACT, APPLE_REQUIRED_FIELDS, "Apple")
    meridian = load_contract(MERIDIAN_CONTRACT, MERIDIAN_REQUIRED_FIELDS, "Meridian")
    apple_hash = file_hash(APPLE_CONTRACT)
    meridian_hash = file_hash(MERIDIAN_CONTRACT)
    decision = system_approval(apple, meridian)
    overlay_eligibility = derive_overlay_eligibility(apple)
    risk = "YES" if interface_risk_remains(apple) else "NO"

    return "\n".join(
        [
            "# Apple-to-Meridian Committee Gate — Reproducible Run Snapshot",
            "",
            "This generated snapshot reads only the two local state contracts listed below. It does not authorize a live trade, allocation, or rebalance.",
            "",
            "## Inputs",
            "",
            f"- Apple contract: `{APPLE_CONTRACT.relative_to(BASE_DIR.parent)}`",
            f"- Apple SHA-256: `{apple_hash}`",
            f"- Meridian contract: `{MERIDIAN_CONTRACT.relative_to(BASE_DIR.parent)}`",
            f"- Meridian SHA-256: `{meridian_hash}`",
            "",
            "## Deterministic gate result",
            "",
            f"- Apple admission status: **{apple['admission_status']}**",
            f"- Meridian single-stock overlay eligibility received from Apple: **{overlay_eligibility}**",
            f"- Meridian governance status: **{meridian['governance_status']}**",
            f"- Integrated committee decision: **{decision}**",
            f"- Interface/date-alignment risk remains: **{risk}**",
            "- Rule: approval for live decision use requires both gates to pass.",
            "",
            "This is an education-only reproducibility record, not investment advice or authorization for a live trade.",
        ]
    ) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the local Committee Gate report.")
    parser.add_argument(
        "--write-report",
        action="store_true",
        help="write the generated snapshot to capstone/docs/committee-gate-run.md",
    )
    args = parser.parse_args()
    report = build_report()
    print(report, end="")
    if args.write_report:
        REPORT_PATH.write_text(report, encoding="utf-8")
        print(f"Generated report written to: {REPORT_PATH.relative_to(BASE_DIR.parent)}")


if __name__ == "__main__":
    main()

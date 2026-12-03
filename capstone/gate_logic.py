"""Shared, deterministic contract validation and gate logic."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


APPLE_REQUIRED_FIELDS = {
    "system_name",
    "ticker",
    "admission_status",
    "evidence_paths",
    "limitations",
    "date_status",
    "handoff",
}
MERIDIAN_REQUIRED_FIELDS = {
    "system_name",
    "decision_status",
    "proposed_live_allocation",
    "governance_status",
    "blocking_controls",
    "downside_stress_result",
    "evidence_paths",
    "date_provenance",
    "reversal_conditions",
}


def validate_contract(contract: Any, required_fields: set[str], name: str) -> dict[str, Any]:
    """Validate the minimum local contract schema and fail loudly when it is broken."""
    if not isinstance(contract, dict):
        raise ValueError(f"{name} contract must be a JSON object.")
    missing = sorted(required_fields - contract.keys())
    if missing:
        raise ValueError(f"{name} contract is missing required fields: {', '.join(missing)}")
    if not isinstance(contract["evidence_paths"], list) or not contract["evidence_paths"]:
        raise ValueError(f"{name} contract must include at least one evidence path.")
    return contract


def load_contract(path: Path, required_fields: set[str], name: str) -> dict[str, Any]:
    """Read and validate a local state contract."""
    try:
        with path.open(encoding="utf-8") as source:
            contract = json.load(source)
    except FileNotFoundError as error:
        raise ValueError(f"{name} contract is missing: {path}") from error
    except json.JSONDecodeError as error:
        raise ValueError(f"{name} contract contains invalid JSON: {error.msg}") from error
    return validate_contract(contract, required_fields, name)


def apple_gate_passed(apple: dict[str, Any]) -> bool:
    """Return whether the Apple admission status has passed."""
    return apple["admission_status"] in {"passed", "admitted"}


def derive_overlay_eligibility(apple: dict[str, Any]) -> str:
    """Translate Apple admission into Meridian's single-stock overlay eligibility."""
    try:
        admission_status = apple["admission_status"]
    except KeyError as error:
        raise ValueError("Apple admission status is required for overlay eligibility.") from error
    eligibility_by_status = {
        "admitted": "eligible_for_overlay_review",
        "defer_not_admitted": "not_eligible_for_overlay_review",
    }
    try:
        return eligibility_by_status[admission_status]
    except KeyError as error:
        raise ValueError(
            f"Unknown Apple admission status for overlay eligibility: {admission_status}"
        ) from error


def meridian_gate_passed(meridian: dict[str, Any]) -> bool:
    """Return whether Meridian governance has passed and permits a decision."""
    return (
        meridian["governance_status"] == "passed"
        and meridian["decision_status"] != "DO_NOT_ALLOCATE_OR_REBALANCE_YET"
    )


def system_approval(apple: dict[str, Any], meridian: dict[str, Any]) -> str:
    """Return approval only when both independent gates have passed."""
    return "APPROVED" if apple_gate_passed(apple) and meridian_gate_passed(meridian) else "BLOCKED"

"""Tests for deterministic Apple-to-Meridian gate approval logic."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import (  # noqa: E402
    APPLE_REQUIRED_FIELDS,
    MERIDIAN_REQUIRED_FIELDS,
    derive_overlay_eligibility,
    simulator_outcome,
    system_approval,
    validate_contract,
)


def valid_apple(status: str = "passed") -> dict:
    return {
        "system_name": "Apple-to-Meridian Committee Gate",
        "ticker": "AAPL",
        "admission_status": status,
        "evidence_paths": ["docs/decision-memo.md"],
        "limitations": ["Example limitation."],
        "date_status": {"status": "example"},
        "handoff": {"direction": "one-way"},
    }


def valid_meridian(status: str = "passed", decision: str = "READY") -> dict:
    return {
        "system_name": "Apple-to-Meridian Committee Gate",
        "decision_status": decision,
        "proposed_live_allocation": "none",
        "governance_status": status,
        "blocking_controls": [],
        "downside_stress_result": "PASS",
        "evidence_paths": ["project-2-submission/docs/decision-memo.md"],
        "date_provenance": {"limitations": []},
        "reversal_conditions": ["Example condition."],
    }


class GateLogicTests(unittest.TestCase):
    def test_blocked_apple_blocks_system_approval(self) -> None:
        self.assertEqual(system_approval(valid_apple("defer_not_admitted"), valid_meridian()), "BLOCKED")

    def test_blocked_meridian_blocks_system_approval(self) -> None:
        self.assertEqual(system_approval(valid_apple(), valid_meridian("blocked")), "BLOCKED")

    def test_only_both_passed_gates_allow_approval(self) -> None:
        self.assertEqual(system_approval(valid_apple(), valid_meridian()), "APPROVED")

    def test_missing_required_fields_fail_loudly(self) -> None:
        broken_apple = valid_apple()
        del broken_apple["ticker"]
        with self.assertRaisesRegex(ValueError, "missing required fields: ticker"):
            validate_contract(broken_apple, APPLE_REQUIRED_FIELDS, "Apple")

        broken_meridian = valid_meridian()
        broken_meridian["evidence_paths"] = []
        with self.assertRaisesRegex(ValueError, "at least one evidence path"):
            validate_contract(broken_meridian, MERIDIAN_REQUIRED_FIELDS, "Meridian")

    def test_simulator_neither_resolved_shows_current_defer_result(self) -> None:
        self.assertEqual(
            simulator_outcome(False, False),
            ("gray", "Current result — defer approval for live decision use."),
        )

    def test_simulator_apple_only_remains_blocked(self) -> None:
        self.assertEqual(
            simulator_outcome(True, False),
            ("amber", "Still blocked — Meridian governance remains unresolved."),
        )

    def test_simulator_meridian_only_remains_blocked(self) -> None:
        self.assertEqual(
            simulator_outcome(False, True),
            ("amber", "Still blocked — Apple admission remains incomplete."),
        )

    def test_simulator_both_resolved_is_hypothetical_gate_ready_only(self) -> None:
        self.assertEqual(
            simulator_outcome(True, True),
            (
                "green",
                "Hypothetical gate-ready state — committee review could resume, but no real trade or allocation is authorized.",
            ),
        )

    def test_current_apple_status_is_not_eligible_for_overlay_review(self) -> None:
        self.assertEqual(
            derive_overlay_eligibility(valid_apple("defer_not_admitted")),
            "not_eligible_for_overlay_review",
        )

    def test_admitted_apple_is_eligible_for_overlay_review_but_meridian_can_block(self) -> None:
        apple = valid_apple("admitted")
        self.assertEqual(derive_overlay_eligibility(apple), "eligible_for_overlay_review")
        self.assertEqual(system_approval(apple, valid_meridian("blocked")), "BLOCKED")

    def test_unknown_apple_status_fails_clearly_for_overlay_handoff(self) -> None:
        with self.assertRaisesRegex(ValueError, "Unknown Apple admission status"):
            derive_overlay_eligibility(valid_apple("unreviewed"))


if __name__ == "__main__":
    unittest.main()

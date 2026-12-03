"""Focused tests for the reproducible Committee Gate runner."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from gate_logic import (  # noqa: E402
    APPLE_REQUIRED_FIELDS,
    MERIDIAN_REQUIRED_FIELDS,
    load_contract,
    system_approval,
    validate_contract,
)
from run_committee_gate import APPLE_CONTRACT, MERIDIAN_CONTRACT, interface_risk_remains  # noqa: E402


class CommitteeGateRunnerTests(unittest.TestCase):
    def test_saved_contracts_produce_current_deferred_decision(self) -> None:
        apple = load_contract(APPLE_CONTRACT, APPLE_REQUIRED_FIELDS, "Apple")
        meridian = load_contract(MERIDIAN_CONTRACT, MERIDIAN_REQUIRED_FIELDS, "Meridian")
        self.assertEqual(apple["admission_status"], "defer_not_admitted")
        self.assertEqual(meridian["governance_status"], "blocked")
        self.assertEqual(system_approval(apple, meridian), "BLOCKED")
        self.assertTrue(interface_risk_remains(apple))

    def test_both_pass_states_are_required_for_gate_ready_result(self) -> None:
        apple = load_contract(APPLE_CONTRACT, APPLE_REQUIRED_FIELDS, "Apple")
        meridian = load_contract(MERIDIAN_CONTRACT, MERIDIAN_REQUIRED_FIELDS, "Meridian")
        apple["admission_status"] = "passed"
        self.assertEqual(system_approval(apple, meridian), "BLOCKED")
        meridian["governance_status"] = "passed"
        meridian["decision_status"] = "READY"
        self.assertEqual(system_approval(apple, meridian), "APPROVED")

    def test_missing_required_status_fields_fail_clearly(self) -> None:
        apple = load_contract(APPLE_CONTRACT, APPLE_REQUIRED_FIELDS, "Apple")
        del apple["admission_status"]
        with self.assertRaisesRegex(ValueError, "missing required fields: admission_status"):
            validate_contract(apple, APPLE_REQUIRED_FIELDS, "Apple")

        meridian = load_contract(MERIDIAN_CONTRACT, MERIDIAN_REQUIRED_FIELDS, "Meridian")
        del meridian["governance_status"]
        with self.assertRaisesRegex(ValueError, "missing required fields: governance_status"):
            validate_contract(meridian, MERIDIAN_REQUIRED_FIELDS, "Meridian")

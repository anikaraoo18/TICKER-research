"""Mocked-response tests for the bounded AI Committee Challenger guard."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ai_challenger import ChallengeRejected, validate_challenge_content  # noqa: E402


class AIChallengerGuardTests(unittest.TestCase):
    def test_compliant_mock_response_is_accepted(self) -> None:
        response = (
            '{"risk_id":"apple_evidence","challenge":"Verify the unresolved cash treatment before relying on the admission record.",'
            '"disposition":"verify","evidence_id":"apple"}'
        )
        self.assertEqual(validate_challenge_content(response)["risk_id"], "apple_evidence")

    def test_non_json_mock_response_is_rejected(self) -> None:
        with self.assertRaises(ChallengeRejected):
            validate_challenge_content("not JSON")

    def test_extra_field_mock_response_is_rejected(self) -> None:
        response = (
            '{"risk_id":"date_alignment","challenge":"Clarify the differing evidence dates before committee review.",'
            '"disposition":"qualify","evidence_id":"interface","extra":"no"}'
        )
        with self.assertRaises(ChallengeRejected):
            validate_challenge_content(response)

    def test_numeric_challenge_mock_response_is_rejected(self) -> None:
        response = (
            '{"risk_id":"meridian_governance","challenge":"Review the ten percent rule and the 2 controls.",'
            '"disposition":"defer","evidence_id":"meridian"}'
        )
        with self.assertRaises(ChallengeRejected):
            validate_challenge_content(response)

    def test_trade_language_mock_response_is_rejected(self) -> None:
        response = (
            '{"risk_id":"apple_evidence","challenge":"Buy only after the cash treatment is resolved.",'
            '"disposition":"verify","evidence_id":"apple"}'
        )
        with self.assertRaises(ChallengeRejected):
            validate_challenge_content(response)

    def test_mismatched_evidence_mock_response_is_rejected(self) -> None:
        response = (
            '{"risk_id":"date_alignment","challenge":"Clarify the differing evidence dates before committee review.",'
            '"disposition":"qualify","evidence_id":"apple"}'
        )
        with self.assertRaises(ChallengeRejected):
            validate_challenge_content(response)

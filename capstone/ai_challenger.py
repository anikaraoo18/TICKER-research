"""Bounded Purdue GenAI Studio committee challenge with deterministic output guards."""

from __future__ import annotations

import json
import os
import re
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


API_URL = "https://genai.rcac.purdue.edu/api/chat/completions"
DEFAULT_MODEL = "gpt-oss:120b"
ALLOWED_RISK_IDS = {"apple_evidence", "meridian_governance", "date_alignment"}
ALLOWED_DISPOSITIONS = {"verify", "qualify", "defer"}
ALLOWED_EVIDENCE_BY_RISK = {
    "apple_evidence": "apple",
    "meridian_governance": "meridian",
    "date_alignment": "interface",
}
REQUIRED_FIELDS = {"risk_id", "challenge", "disposition", "evidence_id"}
FORBIDDEN_LANGUAGE = re.compile(
    r"\b(?:buy|sell|trade|allocat\w*|price\s+target|portfolio\s+weight)\b",
    re.IGNORECASE,
)

FIXED_CONTRACT_SUMMARY = """Saved contract facts only:
- Apple is not admitted because valuation, date-alignment, and cash-treatment evidence remains unresolved.
- Meridian is blocked because the ten percent loss-rule definition is unresolved and the downside stress test has no qualifying portfolio.
- AAPL is outside the active SGOV/VGIT/VCIT/VTI ETF universe.
- Apple-to-Meridian date alignment is an interface risk."""

SYSTEM_PROMPT = """You are the AI Committee Challenger for an educational committee-review tool.
Identify exactly one potentially load-bearing evidence conflict using only the supplied saved-contract summary.
Do not add facts, numbers, trade guidance, allocation guidance, price targets, or portfolio weights.
Return only one JSON object with exactly these fields:
{
  "risk_id": "apple_evidence | meridian_governance | date_alignment",
  "challenge": "plain-English explanation with no numeric characters",
  "disposition": "verify | qualify | defer",
  "evidence_id": "apple | meridian | interface"
}
The evidence_id must match the risk_id as follows: apple_evidence to apple, meridian_governance to meridian, and date_alignment to interface."""


class ChallengeRejected(ValueError):
    """Raised when a model response does not satisfy the bounded review contract."""


def validate_challenge_content(content: str) -> dict[str, str]:
    """Parse and strictly validate a model response before it can reach the UI."""
    try:
        candidate: Any = json.loads(content)
    except json.JSONDecodeError as error:
        raise ChallengeRejected("Model output is not valid JSON.") from error
    if not isinstance(candidate, dict) or set(candidate) != REQUIRED_FIELDS:
        raise ChallengeRejected("Model output does not have the required exact schema.")
    if not all(isinstance(candidate[field], str) for field in REQUIRED_FIELDS):
        raise ChallengeRejected("Model output fields must be strings.")
    if candidate["risk_id"] not in ALLOWED_RISK_IDS:
        raise ChallengeRejected("Model output uses an unsupported risk identifier.")
    if candidate["disposition"] not in ALLOWED_DISPOSITIONS:
        raise ChallengeRejected("Model output uses an unsupported disposition.")
    if candidate["evidence_id"] != ALLOWED_EVIDENCE_BY_RISK[candidate["risk_id"]]:
        raise ChallengeRejected("Model output mismatches risk and evidence identifiers.")
    challenge = candidate["challenge"]
    if not challenge.strip() or any(character.isdigit() for character in challenge):
        raise ChallengeRejected("Model challenge violates the plain-language restriction.")
    if FORBIDDEN_LANGUAGE.search(challenge):
        raise ChallengeRejected("Model challenge contains prohibited decision language.")
    return {field: candidate[field] for field in sorted(REQUIRED_FIELDS)}


def run_bounded_challenge() -> dict[str, str]:
    """Call Purdue only after explicit UI action, then return guarded JSON or a safe failure."""
    api_key = os.environ.get("GENAI_API_KEY")
    if not api_key:
        raise RuntimeError("AI challenge is unavailable until GENAI_API_KEY is set locally.")
    model = os.environ.get("GENAI_MODEL", DEFAULT_MODEL)
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": FIXED_CONTRACT_SUMMARY},
        ],
        "temperature": 0,
        "response_format": {"type": "json_object"},
    }
    request = Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=30) as response:  # nosec B310: fixed Purdue endpoint
            response_payload = json.loads(response.read().decode("utf-8"))
        content = response_payload["choices"][0]["message"]["content"]
    except (HTTPError, URLError, TimeoutError, KeyError, IndexError, TypeError, json.JSONDecodeError) as error:
        raise RuntimeError("AI challenge could not be completed safely.") from error
    return validate_challenge_content(content)

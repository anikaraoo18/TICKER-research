"""Local, evidence-led dashboard for the Apple-to-Meridian Committee Gate."""

from __future__ import annotations

from pathlib import Path
from typing import Any

try:
    import streamlit as st
except ImportError:  # Allows gate-logic tests without launching the interface.
    st = None

from gate_logic import (
    APPLE_REQUIRED_FIELDS,
    MERIDIAN_REQUIRED_FIELDS,
    apple_gate_passed,
    derive_overlay_eligibility,
    load_contract,
    meridian_gate_passed,
    system_approval,
    validate_contract,
)
from ai_challenger import ChallengeRejected, run_bounded_challenge


BASE_DIR = Path(__file__).resolve().parent
APPLE_CONTRACT = BASE_DIR / "data" / "aapl-admission-state.json"
MERIDIAN_CONTRACT = BASE_DIR / "data" / "meridian-governance-state.json"

def simulator_outcome(apple_resolved: bool, meridian_resolved: bool) -> tuple[str, str]:
    """Return the educational, in-memory outcome for hypothetical gate resolution."""
    if apple_resolved and meridian_resolved:
        return (
            "green",
            "Hypothetical gate-ready state — committee review could resume, but no real trade or allocation is authorized.",
        )
    if apple_resolved:
        return "amber", "Still blocked — Meridian governance remains unresolved."
    if meridian_resolved:
        return "amber", "Still blocked — Apple admission remains incomplete."
    return "gray", "Current result — defer approval for live decision use."


def evidence_list(paths: list[str]) -> str:
    return "<br>".join(f"<code>{path}</code>" for path in paths)


def render_card(title: str, status: str, tone: str, detail: str, evidence: list[str]) -> None:
    st.markdown(
        f"""
        <section class="gate-card {tone}">
          <div class="card-title">{title}</div>
          <div class="status-label">{status}</div>
          <div class="card-detail">{detail}</div>
          <div class="evidence">Evidence: {evidence_list(evidence)}</div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    if st is None:
        raise RuntimeError("Streamlit is required. Install capstone/requirements.txt before launching the dashboard.")

    st.set_page_config(page_title="Apple-to-Meridian Committee Gate", layout="wide")
    st.markdown(
        """
        <style>
        .stApp { background: #151a21; color: #edf1f5; }
        .block-container { padding-top: 1.25rem; }
        .gate-card { border-radius: 10px; padding: 18px; min-height: 220px;
                     border: 1px solid #3d4652; background: #222a34; }
        .gate-card.amber { border-left: 7px solid #d99b28; }
        .gate-card.red { border-left: 7px solid #ce4c4c; }
        .gate-card.green { border-left: 7px solid #4f9d69; }
        .card-title { color: #c9d5e4; font-size: 0.95rem; text-transform: uppercase;
                      letter-spacing: .08em; font-weight: 700; }
        .status-label { margin: 13px 0 9px; font-size: 1.05rem; font-weight: 800; }
        .card-detail { line-height: 1.45; }
        .evidence { margin-top: 16px; color: #b9c4d1; font-size: .82rem; }
        .flow { background: #1d2530; border: 1px solid #3d4652; border-radius: 8px;
                padding: 18px; text-align: center; font-weight: 700; color: #d8e3ef; }
        .committee-answer { margin: 12px 0 18px; padding: 13px 16px; border-radius: 8px;
                            background: #27313d; border: 1px solid #617083; color: #edf1f5; }
        .committee-answer strong { color: #d8e3ef; }
        .simulator-result { margin-top: 10px; padding: 12px 14px; border-radius: 8px;
                            border: 1px solid #536172; font-weight: 700; }
        .simulator-result.gray { background: #2c3541; border-left: 6px solid #93a0ae; }
        .simulator-result.amber { background: #3a3020; border-left: 6px solid #d99b28; }
        .simulator-result.green { background: #20372b; border-left: 6px solid #4f9d69; }
        .stCheckbox label, .stCheckbox label p { color: #edf1f5 !important; opacity: 1 !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )

    apple = load_contract(APPLE_CONTRACT, APPLE_REQUIRED_FIELDS, "Apple")
    meridian = load_contract(MERIDIAN_CONTRACT, MERIDIAN_REQUIRED_FIELDS, "Meridian")
    final_status = system_approval(apple, meridian)

    st.title("Apple-to-Meridian Committee Gate")
    st.caption("Local evidence dashboard — live market data and portfolio optimization are not used. The optional bounded AI challenge runs only after user action.")
    st.error("EDUCATION ONLY — NO LIVE TRADING: this dashboard does not authorize, place, or recommend a real trade.")

    st.markdown(
        "<div class='flow'>Apple corporate-finance evidence &nbsp;→&nbsp; AAPL admission status &nbsp;→&nbsp; Meridian portfolio-governance status &nbsp;→&nbsp; integrated committee decision</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <section class="committee-answer">
          <strong>Committee answer</strong><br>
          <strong>Current action:</strong> Defer approval for live decision use &nbsp;|&nbsp;
          <strong>Why:</strong> Apple admission is incomplete and Meridian governance is blocked &nbsp;|&nbsp;
          <strong>Executable allocation:</strong> None. This is not a 0% AAPL allocation; AAPL is outside Meridian's active ETF universe.
        </section>
        """,
        unsafe_allow_html=True,
    )

    apple_passed = apple_gate_passed(apple)
    meridian_passed = meridian_gate_passed(meridian)
    columns = st.columns(3)
    with columns[0]:
        render_card(
            "Apple admission gate",
            "✓ PASSING CONTROL — ADMITTED" if apple_passed else "⚠️ WATCH / DEFER — NOT ADMITTED",
            "green" if apple_passed else "amber",
            "AAPL is not admitted as a single-stock candidate. The Apple record has unresolved valuation-date alignment, cash-treatment, and valuation limitations.",
            apple["evidence_paths"],
        )
    with columns[1]:
        render_card(
            "Meridian governance gate",
            "✓ PASSING CONTROL — PASSED" if meridian_passed else "⛔ BLOCKED — DO NOT ALLOCATE OR REBALANCE YET",
            "green" if meridian_passed else "red",
            "The 10% loss-rule definition is unresolved, and the documented downside stress test produced no qualifying portfolio. No proposed live allocation exists.",
            meridian["evidence_paths"],
        )
    with columns[2]:
        render_card(
            "Integrated committee decision",
            "✓ PASSING CONTROL — APPROVED" if final_status == "APPROVED" else "⛔ BLOCKED — DEFER APPROVAL FOR LIVE DECISION USE",
            "green" if final_status == "APPROVED" else "red",
            "Defer approval for live decision use. AAPL has no portfolio weight because it is not in Meridian's active SGOV/VGIT/VCIT/VTI ETF universe; Meridian's ETF-policy decision remains separately deferred.",
            ["capstone/data/aapl-admission-state.json", "capstone/data/meridian-governance-state.json", "capstone/docs/decision-memo.md"],
        )

    overlay_eligibility = derive_overlay_eligibility(apple)
    st.subheader("Cross-component handoff")
    st.markdown(
        f"""
        <section class="committee-answer">
          <strong>Input passed:</strong> Apple admission status <code>{apple['admission_status']}</code><br>
          <strong>Derived overlay eligibility:</strong> <code>{overlay_eligibility}</code><br>
          <strong>Meridian handling:</strong> {meridian['single_stock_overlay_input']['current_handling']} AAPL remains outside Meridian's active SGOV/VGIT/VCIT/VTI ETF universe; no AAPL portfolio weight is created.<br>
          <strong>Governance boundary:</strong> This handoff does not replace Meridian's separate 10% loss-rule governance gate.
        </section>
        """,
        unsafe_allow_html=True,
    )
    st.caption("Contract paths: `capstone/data/aapl-admission-state.json` → `capstone/data/meridian-governance-state.json`")

    st.subheader("Decision timeline and interface warning")
    st.warning(
        "⚠ DATE MISMATCH / INTERFACE RISK: Apple has no normalized effective date. Its Edition A date is September 1, 2026; its DCF/P-E comparison date is September 9, 2026; and its pro-forma/FCFE comparison date is September 23, 2026. Meridian's decision and snapshot retrieval date is October 22, 2026, with stress execution recorded November 10, 2026. Do not treat these as one date-aligned input without a documented convention."
    )
    st.caption("Apple evidence: `capstone/data/aapl-admission-state.json` · Meridian evidence: `project-2-submission/docs/point-in-time-data-card.md` and `project-2-submission/docs/stress-test-execution-result.md`")

    st.subheader("What would change this?")
    left, right = st.columns(2)
    with left:
        st.markdown("**Apple admission reversal conditions**")
        st.markdown(
            "- A reconciled FCFF build and defensible cash-treatment policy.\n"
            "- A stated diluted-share convention and a common valuation-date convention.\n"
            "- A supported Services-downside case incorporated into the decision."
        )
        st.caption("Evidence: `capstone/README.md`; `capstone/docs/decision-memo.md`")
    with right:
        st.markdown("**Meridian governance reversal conditions**")
        for condition in meridian["reversal_conditions"]:
            st.markdown(f"- {condition}")
        st.caption("Evidence: `project-2-submission/docs/decision-memo.md`")

    st.subheader("Committee Gate Simulator")
    st.caption(
        "Educational-only, in-memory demonstration. These controls do not write to contracts, "
        "change source evidence, or alter the current saved decision."
    )
    simulator_left, simulator_right = st.columns(2)
    with simulator_left:
        apple_resolved = st.checkbox("Hypothetically resolve Apple admission requirements", value=False)
    with simulator_right:
        meridian_resolved = st.checkbox("Hypothetically resolve Meridian governance requirements", value=False)
    simulator_tone, simulator_message = simulator_outcome(apple_resolved, meridian_resolved)
    st.markdown(
        f"<div class='simulator-result {simulator_tone}'>{simulator_message}</div>",
        unsafe_allow_html=True,
    )
    st.caption("Green means only a hypothetical gate-ready state for renewed committee review; it never means an approved trade or allocation.")

    st.subheader("AI Committee Challenger")
    st.caption(
        "Optional bounded review of fixed saved-contract facts. It cannot change contracts, "
        "create an allocation, or make a committee decision."
    )
    if st.button("Run bounded AI challenge"):
        try:
            challenge = run_bounded_challenge()
        except (ChallengeRejected, RuntimeError):
            st.warning("AI challenge output was unavailable or rejected by the safety guard. No AI content was used.")
        else:
            st.info("AI challenge for committee review only — human verification against saved evidence is required.")
            st.json(challenge)
    st.caption("Protocol and review record: `capstone/docs/ai-component-protocol.md`")

    st.subheader("Contract limitations")
    st.markdown("**Apple:** " + " ".join(apple["limitations"]))
    st.markdown("**Meridian:** " + " ".join(meridian["date_provenance"]["limitations"]))
    st.caption("Contract paths: `capstone/data/aapl-admission-state.json` and `capstone/data/meridian-governance-state.json`")

    st.subheader("Top three failure budget")
    st.caption("Monitoring and control list only — not a new recommendation.")
    risk_columns = st.columns(3)
    risks = (
        ("1. Meridian loss-rule definition", "The undefined 10% loss rule keeps Meridian governance blocked."),
        ("2. Apple valuation bridge", "Unreconciled FCFF, cash treatment, and bridge choices keep Apple admission incomplete."),
        ("3. Date-alignment interface", "Unaligned Apple and Meridian evidence dates can prevent reliable gate interpretation."),
    )
    for column, (title, impact) in zip(risk_columns, risks):
        with column:
            st.markdown(
                f"<section class='committee-answer'><strong>{title}</strong><br>{impact}</section>",
                unsafe_allow_html=True,
            )
    st.caption("Detailed priorities and remediation: `capstone/docs/failure-budget.md` · Evidence trace: `capstone/docs/evidence-graph.md`")


if __name__ == "__main__":
    main()

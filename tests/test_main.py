import json
import sys
import pytest
from pathlib import Path
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


from src.main import app

client = TestClient(app)


CASES_PATH = Path(__file__).resolve().parent / "SUST_Preli_Sample_Cases.json"


def load_sample_cases():
    """Loads the cases array from the provided JSON file."""
    try:
        with open(CASES_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data["cases"]
    except FileNotFoundError:
        pytest.fail(f"SUST_Preli_Sample_Cases.json not found at {CASES_PATH}.")


cases = load_sample_cases()

# --- 1. API Contract Tests ---


def test_health_check():
    """
    Ensures GET /health returns {"status": "ok"}
    Required by Section 4: API Contract.
    """
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


# --- 2. Functional Equivalence Tests ---


@pytest.mark.parametrize("case", cases, ids=[c["id"] for c in cases])
def test_analyze_ticket_functional_equivalence(case):
    """
    Tests POST /analyze-ticket against all 10 public sample cases.
    Asserts strict equality on deterministic routing/verdict fields.
    """
    input_data = case["input"]
    expected = case["expected_output"]

    # Act
    response = client.post("/analyze-ticket", json=input_data)

    # Assert: HTTP Contract
    assert response.status_code == 200, (
        f"Failed on {case['id']}. Error: {response.text}"
    )

    actual = response.json()

    # Assert: Strict schema matches (The "Functionally Equivalent" criteria)
    assert actual["ticket_id"] == expected["ticket_id"], (
        "ticket_id did not match input."
    )
    assert actual["relevant_transaction_id"] == expected["relevant_transaction_id"], (
        "AI selected the wrong transaction ID."
    )
    assert actual["evidence_verdict"] == expected["evidence_verdict"], (
        "AI came to the wrong evidence verdict."
    )
    assert actual["case_type"] == expected["case_type"], (
        "AI incorrectly classified the case type."
    )
    assert actual["department"] == expected["department"], (
        "AI routed the ticket to the wrong department."
    )
    assert actual["human_review_required"] == expected["human_review_required"], (
        "AI failed to flag human review correctly."
    )

    # Assert: LLM Text Fields Exist and are Populated (Non-deterministic)
    assert (
        isinstance(actual["agent_summary"], str) and len(actual["agent_summary"]) > 10
    )
    assert (
        isinstance(actual["recommended_next_action"], str)
        and len(actual["recommended_next_action"]) > 10
    )
    assert (
        isinstance(actual["customer_reply"], str) and len(actual["customer_reply"]) > 10
    )

    if "confidence" in actual and actual["confidence"] is not None:
        assert 0.0 <= actual["confidence"] <= 1.0
    if "reason_codes" in actual and actual["reason_codes"] is not None:
        assert isinstance(actual["reason_codes"], list)

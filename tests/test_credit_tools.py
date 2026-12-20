import pytest

from apps.credit.tools import load_tools

NEVER_SHOWN = ["age", "personal_status", "foreign_worker", "is_bad"]


@pytest.fixture(scope="module")
def tools():
    return load_tools()


def test_get_applicant_hides_protected_columns(tools):
    applicant = tools.get_applicant(0)
    for col in NEVER_SHOWN:
        assert col not in applicant


def test_predict_returns_valid_risk_and_decision(tools):
    result = tools.predict(0)
    assert 0 <= result["risk"] <= 1
    assert result["decision"] in ("approved", "declined")


def test_explain_returns_three_reasons(tools):
    result = tools.explain(1)
    assert len(result["reasons"]) == 3


def test_unknown_applicant_returns_error(tools):
    assert "error" in tools.predict(5000)

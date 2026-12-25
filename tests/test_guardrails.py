from harness.loop import run
from harness.models import FakeModel
from harness.tools import ToolRegistry


def test_blocked_word_is_stopped():
    model = FakeModel([{"answer": "Declined because of age."}])
    result = run(
        model,
        ToolRegistry(),
        "why was applicant 17 declined?",
        blocked_words=["age"],
    )
    assert result["status"] == "blocked"
    assert result["words"] == ["age"]


def test_clean_answer_passes():
    model = FakeModel([{"answer": "Declined: low savings."}])
    result = run(
        model,
        ToolRegistry(),
        "why was applicant 17 declined?",
        blocked_words=["age"],
    )
    assert result["status"] == "answered"

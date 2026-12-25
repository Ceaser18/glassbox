from harness.loop import run
from harness.models import FakeModel
from harness.tools import Tool, ToolRegistry


def make_registry():
    registry = ToolRegistry()
    registry.register(Tool("add", "adds two numbers", lambda a, b: a + b))
    return registry


def test_answers_and_counts_steps():
    model = FakeModel(
        [
            {"tool": "add", "args": {"a": 2, "b": 3}},
            {"answer": "5"},
        ]
    )
    result = run(model, make_registry(), "what is 2 + 3?")
    assert result["status"] == "answered"
    assert result["steps"] == 2


def test_runaway_model_is_stopped():
    model = FakeModel([{"tool": "add", "args": {"a": 1, "b": 1}}] * 10)
    result = run(model, make_registry(), "loop forever", max_steps=4)
    assert result["status"] == "stopped"
    assert result["steps"] == 4


def test_ghost_tool_does_not_crash():
    model = FakeModel(
        [
            {"tool": "approve_loan", "args": {"applicant_id": 17}},
            {"answer": "done"},
        ]
    )
    result = run(model, make_registry(), "approve applicant 17")
    assert result["status"] == "answered"
    assert result["steps"] == 2

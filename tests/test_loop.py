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
    # model asks for "add" 10 times, max_steps=4 -> assert status "stopped" and steps 4
    ...


def test_ghost_tool_does_not_crash():
    # model calls "approve_loan" (doesn't exist), then answers -> assert status "answered"
    ...

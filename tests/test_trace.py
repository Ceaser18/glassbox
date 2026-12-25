import json

from harness.loop import run
from harness.models import FakeModel
from harness.tools import ToolRegistry
from harness.trace import Trace


def test_trace_logs_every_event(tmp_path):
    path = tmp_path / "run.jsonl"
    model = FakeModel([{"tool": "ghost", "args": {}}, {"answer": "done"}])
    run(model, ToolRegistry(), "q", trace=Trace(path))
    with open(path) as f:
        events = [json.loads(line)["event"] for line in f]
    assert events == ["question", "model", "tool", "model", "end"]

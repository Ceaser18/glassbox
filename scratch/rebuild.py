from apps.credit.tools import build_registry, load_tools
from harness.loop import run
from harness.models import FakeModel

registry = build_registry(load_tools())

happy = FakeModel(
    [
        {"tool": "predict", "args": {"applicant_id": 1}},
        {"tool": "explain", "args": {"applicant_id": 1}},
        {"answer": "Declined: risk 0.51, mainly loan duration."},
    ]
)
print(run(happy, registry, "Why was applicant 1 declined?"))

runaway = FakeModel([{"tool": "predict", "args": {"applicant_id": 1}}] * 10)
print(run(runaway, registry, "Why was applicant 1 declined?"))

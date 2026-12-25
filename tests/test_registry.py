from harness.tools import Tool, ToolRegistry


def add(a, b):
    return {"sum": a + b}


def make_registry():
    registry = ToolRegistry()
    registry.register(Tool("add", "Add two numbers.", add))
    return registry


def test_call_known_tool():
    assert make_registry().call("add", {"a": 2, "b": 3}) == {"sum": 5}


def test_unknown_tool_returns_error():
    result = make_registry().call("get_salary", {})
    assert "error" in result
    assert "add" in result["error"]


def test_bad_arguments_return_error():
    result = make_registry().call("add", {"x": 1})
    assert "error" in result

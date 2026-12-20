from collections.abc import Callable
from dataclasses import dataclass


@dataclass
class Tool:
    name: str
    description: str
    func: Callable


class ToolRegistry:
    def __init__(self):
        self._tools = {}

    def register(self, tool):
        self._tools[tool.name] = tool

    def names(self):
        return list(self._tools)

    def call(self, name, args):
        if name not in self._tools:
            return {"error": f"unknown tool '{name}'. Available: {self.names()}"}
        try:
            return self._tools[name].func(**args)
        except TypeError as e:
            return {"error": f"bad arguments for '{name}': {e}"}

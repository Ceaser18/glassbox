from abc import ABC, abstractmethod


class Model(ABC):
    """Reads the chat history, replies with a tool call or an answer."""

    @abstractmethod
    def respond(self, messages):
        """Return {"tool": name, "args": {...}} or {"answer": text}."""


class FakeModel(Model):
    """Replays a fixed script. No AI, so loop tests are free and repeatable."""

    def __init__(self, script):
        self.script = script
        self.calls = 0

    def respond(self, messages):
        reply = self.script[self.calls]
        self.calls += 1
        return reply

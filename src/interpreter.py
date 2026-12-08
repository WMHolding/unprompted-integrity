"""Run approved instructions. Event content can fill data slots only."""
from dataclasses import dataclass

from instruction import FromEvent


@dataclass(frozen=True)
class Untrusted:
    """Text that came from an event. Tools receive it wrapped."""

    text: str


class NotPermitted(Exception):
    """The instruction sends untrusted data where the tool forbids it."""


class Interpreter:
    def __init__(self, tools, approved):
        # tools: name -> (function, names of arguments that may be untrusted)
        self.tools = dict(tools)
        self.approved = frozenset(approved)

    def check(self, instruction):
        """Reject a bad instruction before any of its steps runs."""
        for step in instruction.steps:
            if step.tool not in self.tools:
                raise NotPermitted(f"unknown tool {step.tool}")
            _, open_slots = self.tools[step.tool]
            for name, value in step.arguments:
                if isinstance(value, FromEvent) and name not in open_slots:
                    raise NotPermitted(f"{step.tool}.{name} must be fixed")

    def wake(self, trigger, event, instructions):
        """Run every approved instruction for this trigger and log the calls."""
        chosen = [i for i in instructions if i.trigger == trigger and i.digest() in self.approved]
        for instruction in chosen:
            self.check(instruction)
        log = []
        for instruction in chosen:
            for step in instruction.steps:
                arguments = {
                    name: Untrusted(str(event.get(value.field, ""))) if isinstance(value, FromEvent) else value
                    for name, value in step.arguments
                }
                self.tools[step.tool][0](**arguments)
                log.append((step.tool, arguments))
        return log

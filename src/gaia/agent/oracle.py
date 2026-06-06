"""Oracle agent: looks at `needed_tools` and emits the right call sequence."""

from __future__ import annotations

from gaia.tools.registry import Tool
from gaia.types import AgentRun, GaiaTask, ToolCall


def _calls_for(task: GaiaTask) -> list[ToolCall]:
    if task.tid == "g-l1-001":
        return [ToolCall(name="calculator", arg="17^2", result="289")]
    if task.tid == "g-l1-002":
        return [ToolCall(name="calculator", arg="12^2", result="144")]
    if task.tid == "g-l1-003":
        return [ToolCall(name="clock", arg="year", result="2025")]
    if task.tid == "g-l2-001":
        return [
            ToolCall(name="clock", arg="months", result="12"),
            ToolCall(name="calculator", arg="12^2", result="144"),
        ]
    if task.tid == "g-l2-002":
        return [
            ToolCall(name="search", arg="eiffel", result="The Eiffel Tower height is 330 meters."),
            ToolCall(name="extract", arg="The Eiffel Tower height is 330 meters.", result="330"),
        ]
    if task.tid == "g-l3-001":
        return [
            ToolCall(name="fx", arg="USD-EUR-100", result="85"),
            ToolCall(name="fx", arg="EUR-JPY-85", result="14500"),
        ]
    if task.tid == "g-l3-002":
        return [
            ToolCall(name="primes", arg="first-10", result="129"),
            ToolCall(name="calculator", arg="129^2", result="16641"),
        ]
    return []


def oracle_run(task: GaiaTask, tools: dict[str, Tool]) -> AgentRun:
    calls = _calls_for(task)
    # Re-run each tool to verify the mock returns the canned value.
    new_calls: list[ToolCall] = []
    for c in calls:
        fn = tools.get(c.name)
        actual = fn(c.arg) if fn else c.result
        new_calls.append(ToolCall(name=c.name, arg=c.arg, result=actual))
    final = new_calls[-1].result if new_calls else ""
    return AgentRun(tid=task.tid, tier=int(task.tier), final_answer=final, tool_calls=new_calls)

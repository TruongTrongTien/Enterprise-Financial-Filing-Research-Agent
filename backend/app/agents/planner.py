from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class ToolDefinition:
    name: str
    description: str
    parameters: dict[str, object]


@dataclass(frozen=True)
class ToolCall:
    tool_name: str
    arguments: dict[str, object]


@dataclass(frozen=True)
class PlannerRequest:
    conversation_id: str
    user_message: str
    memory: dict[str, object]
    tools: list[ToolDefinition]
    tool_results: list[dict[str, object]] = field(default_factory=list)


@dataclass(frozen=True)
class PlannerDecision:
    decision_type: str
    tool_call: ToolCall | None = None
    message: str = ""

    @classmethod
    def tool(cls, tool_call: ToolCall) -> "PlannerDecision":
        return cls(decision_type="tool_call", tool_call=tool_call)

    @classmethod
    def final_answer(cls, message: str) -> "PlannerDecision":
        return cls(decision_type="final_answer", message=message)

    @classmethod
    def clarification(cls, message: str) -> "PlannerDecision":
        return cls(decision_type="clarification", message=message)

    @classmethod
    def unsupported(cls, message: str) -> "PlannerDecision":
        return cls(decision_type="unsupported", message=message)


class Planner(Protocol):
    def plan_next_step(self, request: PlannerRequest) -> PlannerDecision:
        """Return the next planner decision for an agent turn."""


class FakePlanner:
    def __init__(self, decisions: list[PlannerDecision]) -> None:
        self._decisions = list(decisions)

    def plan_next_step(self, request: PlannerRequest) -> PlannerDecision:
        if not self._decisions:
            return PlannerDecision.unsupported("No planner decision was configured.")
        return self._decisions.pop(0)

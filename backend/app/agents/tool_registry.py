from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from pydantic import BaseModel, ValidationError

from app.agents.planner import ToolDefinition


class UnknownToolError(ValueError):
    pass


class ToolValidationError(ValueError):
    pass


@dataclass(frozen=True)
class RegisteredTool:
    name: str
    description: str
    args_model: type[BaseModel]
    handler: Callable[[BaseModel], dict[str, object]]


@dataclass(frozen=True)
class ToolExecutionResult:
    tool_name: str
    output: dict[str, object]


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, RegisteredTool] = {}

    def register(
        self,
        name: str,
        description: str,
        args_model: type[BaseModel],
        handler: Callable[[BaseModel], dict[str, object]],
    ) -> None:
        self._tools[name] = RegisteredTool(name, description, args_model, handler)

    def definitions(self) -> list[ToolDefinition]:
        return [
            ToolDefinition(
                name=tool.name,
                description=tool.description,
                parameters=tool.args_model.model_json_schema(),
            )
            for tool in self._tools.values()
        ]

    def run(self, name: str, arguments: dict[str, object]) -> ToolExecutionResult:
        tool = self._tools.get(name)
        if tool is None:
            raise UnknownToolError(f"Unknown tool: {name}")
        try:
            parsed_args = tool.args_model.model_validate(arguments)
        except ValidationError as exc:
            raise ToolValidationError(str(exc)) from exc
        return ToolExecutionResult(tool_name=name, output=tool.handler(parsed_args))

import pytest
from pydantic import BaseModel, Field

from app.agents.tool_registry import ToolRegistry, ToolValidationError, UnknownToolError


class EchoArgs(BaseModel):
    text: str = Field(min_length=1)


def test_tool_registry_runs_registered_tool() -> None:
    registry = ToolRegistry()
    registry.register("echo", "Echo text", EchoArgs, lambda args: {"echo": args.text})

    result = registry.run("echo", {"text": "hello"})

    assert result.tool_name == "echo"
    assert result.output == {"echo": "hello"}


def test_tool_registry_rejects_unknown_tool() -> None:
    registry = ToolRegistry()

    with pytest.raises(UnknownToolError):
        registry.run("missing", {})


def test_tool_registry_rejects_invalid_arguments() -> None:
    registry = ToolRegistry()
    registry.register("echo", "Echo text", EchoArgs, lambda args: {"echo": args.text})

    with pytest.raises(ToolValidationError):
        registry.run("echo", {"text": ""})

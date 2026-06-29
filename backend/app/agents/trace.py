from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TraceEntry:
    step_index: int
    step_type: str
    name: str
    input_json: dict[str, object]
    output_json: dict[str, object]
    status: str
    duration_ms: int = 0


class TraceRecorder:
    def __init__(self) -> None:
        self.entries: list[TraceEntry] = []

    def record(
        self,
        step_type: str,
        name: str,
        input_json: dict[str, object],
        output_json: dict[str, object],
        status: str,
        duration_ms: int = 0,
    ) -> TraceEntry:
        entry = TraceEntry(
            step_index=len(self.entries) + 1,
            step_type=step_type,
            name=name,
            input_json=input_json,
            output_json=output_json,
            status=status,
            duration_ms=duration_ms,
        )
        self.entries.append(entry)
        return entry

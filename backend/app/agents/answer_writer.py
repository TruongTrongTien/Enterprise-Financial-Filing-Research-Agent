from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class WrittenAnswer:
    message: str
    citations: list[dict[str, object]] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)


class AnswerWriter:
    def write(self, tool_results: list[dict[str, object]]) -> WrittenAnswer:
        citations: list[dict[str, object]] = []
        limitations: list[str] = []
        summary_parts: list[str] = []

        for result in tool_results:
            output = result.get("output", {})
            limitations.extend(output.get("limitations", []))
            if "answer" in output:
                summary_parts.append(str(output["answer"]))
            for theme in output.get("themes", []):
                summary_parts.append(
                    f"{theme['classification']}: {theme['theme']} - {theme['summary']}"
                )
                citations.extend(theme.get("citations", []))
            if "summary" in output and output["summary"]:
                summary_parts.append(str(output["summary"]))
                citations.extend(output.get("citations", []))
            if "explanation" in output:
                summary_parts.append(str(output["explanation"]))
                citations.extend(output.get("citations", []))
            citations.extend(output.get("citations", []))

        if not summary_parts:
            return WrittenAnswer(
                message="I could not produce a supported answer from the available tool results.",
                citations=citations,
                limitations=limitations or ["No usable tool output was returned."],
            )

        unique_citations: list[dict[str, object]] = []
        seen: set[tuple[object, object]] = set()
        for citation in citations:
            key = (citation.get("chunk_id"), citation.get("source_url"))
            if key not in seen:
                seen.add(key)
                unique_citations.append(citation)

        return WrittenAnswer(
            message=" ".join(summary_parts),
            citations=unique_citations,
            limitations=limitations,
        )

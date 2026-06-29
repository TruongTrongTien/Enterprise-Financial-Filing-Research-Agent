from __future__ import annotations

from app.agents.answer_writer import AnswerWriter
from app.agents.citation_verifier import CitationVerifier
from app.agents.memory import ConversationMemoryStore
from app.agents.planner import Planner, PlannerRequest
from app.agents.tool_registry import ToolRegistry, ToolValidationError, UnknownToolError
from app.agents.trace import TraceRecorder
from app.schemas.chat import (
    ChatCitation,
    ChatMemorySnapshot,
    ChatResponse,
    ChatTraceEntry,
    ChatVerification,
)


class AgentOrchestrator:
    def __init__(
        self,
        planner: Planner,
        tool_registry: ToolRegistry,
        memory_store: ConversationMemoryStore,
        answer_writer: AnswerWriter,
        citation_verifier: CitationVerifier,
    ) -> None:
        self.planner = planner
        self.tool_registry = tool_registry
        self.memory_store = memory_store
        self.answer_writer = answer_writer
        self.citation_verifier = citation_verifier

    def run(self, conversation_id: str | None, message: str) -> ChatResponse:
        trace = TraceRecorder()
        conversation = self.memory_store.get_or_create_conversation(conversation_id)
        self.memory_store.append_message(conversation.id, "user", message)
        memory = self.memory_store.get_memory_snapshot(conversation.id)
        tool_results: list[dict[str, object]] = []
        limitations: list[str] = []

        decision = self.planner.plan_next_step(
            PlannerRequest(
                conversation_id=conversation.id,
                user_message=message,
                memory=memory,
                tools=self.tool_registry.definitions(),
                tool_results=[],
            )
        )
        trace.record(
            "planner",
            self.planner.__class__.__name__,
            {"message": message, "memory": memory},
            {"decision_type": decision.decision_type, "message": decision.message},
            "completed",
        )

        if decision.decision_type == "tool_call" and decision.tool_call is not None:
            try:
                result = self.tool_registry.run(
                    decision.tool_call.tool_name, decision.tool_call.arguments
                )
                tool_results.append({"tool_name": result.tool_name, "output": result.output})
                trace.record(
                    "tool",
                    result.tool_name,
                    decision.tool_call.arguments,
                    result.output,
                    "completed",
                )
                updates = result.output.get("memory_updates", {})
                if isinstance(updates, dict):
                    memory = self.memory_store.update_memory(conversation.id, updates)
            except (UnknownToolError, ToolValidationError) as exc:
                limitations.append(str(exc))
                trace.record(
                    "tool",
                    decision.tool_call.tool_name,
                    decision.tool_call.arguments,
                    {"error": str(exc)},
                    "failed",
                )
        elif decision.decision_type == "clarification":
            memory = self.memory_store.update_memory(
                conversation.id, {"unresolved_question": decision.message}
            )
            tool_results.append(
                {
                    "tool_name": "clarification",
                    "output": {"answer": decision.message, "citations": [], "limitations": []},
                }
            )
        elif decision.decision_type in {"unsupported", "final_answer"}:
            tool_results.append(
                {
                    "tool_name": decision.decision_type,
                    "output": {"answer": decision.message, "citations": [], "limitations": []},
                }
            )

        written = self.answer_writer.write(tool_results)
        trace.record(
            "writer",
            self.answer_writer.__class__.__name__,
            {"tool_result_count": len(tool_results)},
            {"message": written.message, "citation_count": len(written.citations)},
            "completed",
        )
        verification = self.citation_verifier.verify(written.message, written.citations)
        trace.record(
            "verifier",
            self.citation_verifier.__class__.__name__,
            {"citation_count": len(written.citations)},
            {"status": verification.status, "warnings": verification.warnings},
            "completed",
        )
        self.memory_store.append_message(
            conversation.id,
            "assistant",
            written.message,
            {"verification_status": verification.status},
        )

        return ChatResponse(
            conversation_id=conversation.id,
            assistant_message=written.message,
            citations=[ChatCitation(**citation) for citation in written.citations],
            verification=ChatVerification(status=verification.status, warnings=verification.warnings),
            technical_trace=[
                ChatTraceEntry(
                    step_index=entry.step_index,
                    step_type=entry.step_type,
                    name=entry.name,
                    status=entry.status,
                    input_json=entry.input_json,
                    output_json=entry.output_json,
                    duration_ms=entry.duration_ms,
                )
                for entry in trace.entries
            ],
            memory=ChatMemorySnapshot(**memory),
            limitations=limitations + written.limitations,
        )

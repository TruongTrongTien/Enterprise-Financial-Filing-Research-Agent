from app.agents.answer_writer import AnswerWriter
from app.agents.citation_verifier import CitationVerifier
from app.agents.trace import TraceRecorder


def test_answer_writer_uses_comparison_tool_output() -> None:
    writer = AnswerWriter()

    answer = writer.write(
        [
            {
                "tool_name": "compare_risk_factors",
                "output": {
                    "themes": [
                        {
                            "theme": "artificial intelligence",
                            "classification": "added",
                            "summary": "AI regulation appears as a new risk.",
                            "citations": [
                                {
                                    "chunk_id": 2,
                                    "section_name": "Risk Factors",
                                    "source_url": "sample-data/filings/AAPL-2023-10K-risk-factors.txt",
                                }
                            ],
                        }
                    ],
                    "limitations": [],
                },
            }
        ]
    )

    assert "artificial intelligence" in answer.message
    assert answer.citations[0]["chunk_id"] == 2


def test_citation_verifier_marks_answer_without_citations_unsupported() -> None:
    verifier = CitationVerifier()

    result = verifier.verify("Unsupported answer", [])

    assert result.status == "unsupported"
    assert result.warnings == ["No citations were returned for the answer."]


def test_trace_recorder_assigns_step_indexes() -> None:
    recorder = TraceRecorder()

    recorder.record("planner", "FakePlanner", {"message": "hello"}, {"decision": "tool_call"}, "completed")
    recorder.record("tool", "search_filing", {"ticker": "AAPL"}, {"chunks": []}, "completed")

    assert recorder.entries[0].step_index == 1
    assert recorder.entries[1].step_index == 2



from app.agents.memory import ConversationMemoryStore
from app.agents.orchestrator import AgentOrchestrator
from app.agents.planner import FakePlanner, PlannerDecision, ToolCall
from app.tools.filing_tools import build_filing_tool_registry
from tests.test_filing_tools import seed_aapl_filings


def test_orchestrator_runs_planned_tool_and_persists_memory(sqlite_session) -> None:
    seed_aapl_filings(sqlite_session)
    planner = FakePlanner(
        [
            PlannerDecision.tool(
                ToolCall(
                    tool_name="compare_risk_factors",
                    arguments={"ticker": "AAPL", "base_year": 2022, "comparison_year": 2023},
                )
            )
        ]
    )
    orchestrator = AgentOrchestrator(
        planner=planner,
        tool_registry=build_filing_tool_registry(sqlite_session),
        memory_store=ConversationMemoryStore(sqlite_session),
        answer_writer=AnswerWriter(),
        citation_verifier=CitationVerifier(),
    )

    response = orchestrator.run(None, "Compare Apple AI risk language between 2022 and 2023.")

    assert response.conversation_id
    assert "artificial intelligence" in response.assistant_message
    assert response.memory.ticker == "AAPL"
    assert response.memory.selected_years == [2022, 2023]
    assert response.technical_trace[0].step_type == "planner"
    assert response.technical_trace[1].name == "compare_risk_factors"

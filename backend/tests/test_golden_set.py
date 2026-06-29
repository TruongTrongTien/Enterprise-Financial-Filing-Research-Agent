"""Golden-set tests: deterministic agent runs over the controlled AAPL fixtures.

These mirror the prompts in `docs/09_testing/07_golden_set.md`. They use the
`FakePlanner` so the assertions don't depend on Azure OpenAI; the goal is to
guarantee the orchestrator/tool/memory/trace pipeline stays consistent for the
demo prompts.
"""

from app.agents.answer_writer import AnswerWriter
from app.agents.citation_verifier import CitationVerifier
from app.agents.memory import ConversationMemoryStore
from app.agents.orchestrator import AgentOrchestrator
from app.agents.planner import FakePlanner, PlannerDecision, ToolCall
from app.tools.filing_tools import build_filing_tool_registry
from tests.test_filing_tools import seed_aapl_filings


def _orchestrator(session, decisions):
    return AgentOrchestrator(
        planner=FakePlanner(decisions),
        tool_registry=build_filing_tool_registry(session),
        memory_store=ConversationMemoryStore(session),
        answer_writer=AnswerWriter(),
        citation_verifier=CitationVerifier(),
    )


def test_golden_g1_year_over_year_comparison(sqlite_session) -> None:
    seed_aapl_filings(sqlite_session)
    orchestrator = _orchestrator(
        sqlite_session,
        [
            PlannerDecision.tool(
                ToolCall(
                    tool_name="compare_risk_factors",
                    arguments={"ticker": "AAPL", "base_year": 2022, "comparison_year": 2023},
                )
            )
        ],
    )

    response = orchestrator.run(
        None, "Compare Apple's risk factor language between 2022 and 2023."
    )

    assert response.conversation_id
    assert "artificial intelligence" in response.assistant_message.lower()
    assert response.memory.ticker == "AAPL"
    assert response.memory.selected_years == [2022, 2023]
    assert response.memory.last_tool_name == "compare_risk_factors"
    tool_steps = [step for step in response.technical_trace if step.step_type == "tool"]
    assert tool_steps and tool_steps[0].name == "compare_risk_factors"
    assert tool_steps[0].status == "completed"


def test_golden_g3_memory_followup(sqlite_session) -> None:
    seed_aapl_filings(sqlite_session)
    orchestrator = _orchestrator(
        sqlite_session,
        [
            PlannerDecision.tool(
                ToolCall(
                    tool_name="compare_risk_factors",
                    arguments={"ticker": "AAPL", "base_year": 2022, "comparison_year": 2023},
                )
            ),
            PlannerDecision.tool(
                ToolCall(
                    tool_name="summarize_section",
                    arguments={"ticker": "AAPL", "fiscal_year": 2023, "section_name": "Risk Factors"},
                )
            ),
        ],
    )

    first = orchestrator.run(None, "Compare Apple's risk factor language between 2022 and 2023.")
    second = orchestrator.run(
        first.conversation_id, "Summarize the risk factors section of the 2023 filing."
    )

    assert second.conversation_id == first.conversation_id
    assert second.memory.ticker == "AAPL"
    assert 2023 in second.memory.selected_years
    assert second.memory.last_tool_name == "summarize_section"


def test_golden_g5_unsupported_ticker_returns_limitation(sqlite_session) -> None:
    seed_aapl_filings(sqlite_session)
    orchestrator = _orchestrator(
        sqlite_session,
        [
            PlannerDecision.tool(
                ToolCall(
                    tool_name="compare_risk_factors",
                    arguments={"ticker": "MSFT", "base_year": 2022, "comparison_year": 2023},
                )
            )
        ],
    )

    response = orchestrator.run(
        None, "Compare Microsoft's AI risk factors between 2022 and 2023."
    )

    assert response.memory.ticker == "MSFT"
    # No themes returned -> verifier should flag unsupported.
    assert response.verification.status == "unsupported"
    # The tool's limitation propagates into the response.
    assert any("not found" in lim.lower() for lim in response.limitations)

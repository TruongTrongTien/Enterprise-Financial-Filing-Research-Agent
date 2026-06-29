from app.agents.planner import FakePlanner, PlannerDecision, PlannerRequest, ToolCall


def test_fake_planner_returns_configured_tool_call() -> None:
    planner = FakePlanner(
        [
            PlannerDecision.tool(
                ToolCall(
                    tool_name="search_filing",
                    arguments={"ticker": "AAPL", "query": "AI risks"},
                )
            )
        ]
    )

    decision = planner.plan_next_step(
        PlannerRequest(
            conversation_id="conversation-1",
            user_message="Compare Apple AI risks.",
            memory={},
            tools=[],
            tool_results=[],
        )
    )

    assert decision.decision_type == "tool_call"
    assert decision.tool_call is not None
    assert decision.tool_call.tool_name == "search_filing"
    assert decision.tool_call.arguments["ticker"] == "AAPL"


def test_fake_planner_returns_unsupported_after_script_is_exhausted() -> None:
    planner = FakePlanner([])

    decision = planner.plan_next_step(
        PlannerRequest(
            conversation_id="conversation-1",
            user_message="What changed?",
            memory={},
            tools=[],
            tool_results=[],
        )
    )

    assert decision.decision_type == "unsupported"
    assert decision.message == "No planner decision was configured."

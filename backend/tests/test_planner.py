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



from app.agents.planner import ToolDefinition
from app.providers.azure_openai import AzureOpenAIPlanner


class FakeToolCallFunction:
    name = "search_filing"
    arguments = '{"ticker": "AAPL", "query": "AI risks"}'


class FakeToolCall:
    function = FakeToolCallFunction()


class FakeMessage:
    tool_calls = [FakeToolCall()]
    content = None


class FakeChoice:
    message = FakeMessage()


class FakeCompletion:
    choices = [FakeChoice()]


class FakeCompletions:
    def create(self, **kwargs):
        self.kwargs = kwargs
        return FakeCompletion()


class FakeChat:
    def __init__(self) -> None:
        self.completions = FakeCompletions()


class FakeClient:
    def __init__(self) -> None:
        self.chat = FakeChat()


def test_azure_openai_planner_maps_tool_call_to_internal_decision() -> None:
    client = FakeClient()
    planner = AzureOpenAIPlanner(client=client, deployment_name="test-chat")

    decision = planner.plan_next_step(
        PlannerRequest(
            conversation_id="conversation-1",
            user_message="Search Apple AI risks.",
            memory={},
            tools=[
                ToolDefinition(
                    name="search_filing",
                    description="Search filing chunks",
                    parameters={"type": "object", "properties": {"ticker": {"type": "string"}}},
                )
            ],
            tool_results=[],
        )
    )

    assert decision.decision_type == "tool_call"
    assert decision.tool_call is not None
    assert decision.tool_call.tool_name == "search_filing"
    assert decision.tool_call.arguments["ticker"] == "AAPL"

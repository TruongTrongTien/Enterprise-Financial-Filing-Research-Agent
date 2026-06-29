from sqlalchemy import select

from app.agents.memory import ConversationMemoryStore
from app.db.models import AgentTrace, ChatMessage, Conversation


def test_conversation_memory_store_persists_messages_and_context(sqlite_session) -> None:
    store = ConversationMemoryStore(sqlite_session)

    conversation = store.get_or_create_conversation(None)
    store.append_message(conversation.id, "user", "Compare Apple 2022 and 2023 risks.")
    store.update_memory(
        conversation.id,
        {
            "ticker": "AAPL",
            "selected_years": [2022, 2023],
            "selected_filing_ids": [1, 2],
            "last_tool_name": "compare_risk_factors",
            "last_retrieved_chunk_ids": [10, 11],
        },
    )

    messages = sqlite_session.scalars(select(ChatMessage)).all()
    memory = store.get_memory_snapshot(conversation.id)

    assert len(messages) == 1
    assert messages[0].role == "user"
    assert memory["ticker"] == "AAPL"
    assert memory["selected_years"] == [2022, 2023]
    assert memory["last_tool_name"] == "compare_risk_factors"


def test_agent_trace_model_can_store_json_payloads(sqlite_session) -> None:
    conversation = Conversation(id="conv-1", title="Trace test", status="active")
    sqlite_session.add(conversation)
    sqlite_session.flush()

    trace = AgentTrace(
        conversation_id=conversation.id,
        message_id=None,
        step_index=1,
        step_type="planner",
        name="FakePlanner",
        input_json={"message": "hello"},
        output_json={"decision_type": "tool_call"},
        status="completed",
        duration_ms=3,
    )
    sqlite_session.add(trace)
    sqlite_session.commit()

    stored = sqlite_session.scalar(select(AgentTrace))

    assert stored is not None
    assert stored.output_json["decision_type"] == "tool_call"

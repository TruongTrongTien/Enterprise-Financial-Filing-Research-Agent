from __future__ import annotations

from uuid import uuid4

from sqlalchemy.orm import Session

from app.db.models import ChatMessage, Conversation, ResearchMemory


class ConversationMemoryStore:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_or_create_conversation(self, conversation_id: str | None) -> Conversation:
        if conversation_id:
            conversation = self.session.get(Conversation, conversation_id)
            if conversation is not None:
                return conversation

        conversation = Conversation(id=conversation_id or str(uuid4()))
        self.session.add(conversation)
        self.session.flush()
        self.session.add(ResearchMemory(conversation_id=conversation.id))
        self.session.flush()
        return conversation

    def append_message(
        self,
        conversation_id: str,
        role: str,
        content: str,
        metadata: dict[str, object] | None = None,
    ) -> ChatMessage:
        message = ChatMessage(
            conversation_id=conversation_id,
            role=role,
            content=content,
            metadata_json=metadata or {},
        )
        self.session.add(message)
        self.session.flush()
        return message

    def get_memory_snapshot(self, conversation_id: str) -> dict[str, object]:
        memory = self.session.get(ResearchMemory, conversation_id)
        if memory is None:
            return {
                "ticker": None,
                "company_name": None,
                "selected_filing_ids": [],
                "selected_years": [],
                "selected_sections": [],
                "last_tool_name": None,
                "last_retrieved_chunk_ids": [],
                "unresolved_question": None,
            }
        return {
            "ticker": memory.ticker,
            "company_name": memory.company_name,
            "selected_filing_ids": memory.selected_filing_ids or [],
            "selected_years": memory.selected_years or [],
            "selected_sections": memory.selected_sections or [],
            "last_tool_name": memory.last_tool_name,
            "last_retrieved_chunk_ids": memory.last_retrieved_chunk_ids or [],
            "unresolved_question": memory.unresolved_question,
        }

    def update_memory(self, conversation_id: str, updates: dict[str, object]) -> dict[str, object]:
        memory = self.session.get(ResearchMemory, conversation_id)
        if memory is None:
            memory = ResearchMemory(conversation_id=conversation_id)
            self.session.add(memory)
            self.session.flush()

        for field_name, value in updates.items():
            if hasattr(memory, field_name):
                setattr(memory, field_name, value)

        self.session.flush()
        return self.get_memory_snapshot(conversation_id)

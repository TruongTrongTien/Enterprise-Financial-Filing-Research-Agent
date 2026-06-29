from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.agents.answer_writer import AnswerWriter
from app.agents.citation_verifier import CitationVerifier
from app.agents.memory import ConversationMemoryStore
from app.agents.orchestrator import AgentOrchestrator
from app.core.config import settings
from app.db.session import get_session
from app.providers.azure_openai import build_default_planner
from app.schemas.chat import ChatRequest, ChatResponse
from app.tools.filing_tools import build_filing_tool_registry

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def create_chat_turn(
    request: ChatRequest, session: Session = Depends(get_session)
) -> ChatResponse:
    planner = build_default_planner(settings)
    orchestrator = AgentOrchestrator(
        planner=planner,
        tool_registry=build_filing_tool_registry(session),
        memory_store=ConversationMemoryStore(session),
        answer_writer=AnswerWriter(),
        citation_verifier=CitationVerifier(),
    )
    response = orchestrator.run(request.conversation_id, request.message)
    session.commit()
    return response

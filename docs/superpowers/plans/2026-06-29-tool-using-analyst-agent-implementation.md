# Tool-Using Analyst Agent Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build Milestone 2: a chat-first, LLM-planned, tool-using filing analyst agent with persistent conversation memory, technical traces, citations, verification, and a chat UI.

**Architecture:** Add an `AgentOrchestrator` behind `POST /chat`. The orchestrator loads memory, asks a provider-neutral `Planner` for tool decisions, validates and runs registered filing tools, writes the final answer, verifies citation support, persists memory and trace, and returns the full response to the frontend. Azure OpenAI-compatible planning is the default provider path; fake planners keep automated tests deterministic.

**Tech Stack:** Python 3.12, FastAPI, Pydantic, SQLAlchemy, Postgres/SQLite tests, Azure OpenAI-compatible OpenAI Python client, React/Next.js, TypeScript, Docker Compose.

## Global Constraints

- LLM planning comes first: the model chooses tools automatically from natural language.
- Keep a small internal planner abstraction; do not leak Azure/OpenAI payload shapes into the orchestrator.
- The backend may execute only registered tools with schema-validated arguments.
- Store both chat messages and structured research context.
- Use focused tools only: `search_filing`, `answer_with_citations`, `compare_risk_factors`, `summarize_section`, and `explain_citation`.
- Keep answer writing and citation verification separate from planning.
- Return a technical trace in the chat response.
- Do not add streaming, vector memory, multi-company workflow, production auth, or broad SEC ingestion in this milestone.
- Update SDLC docs as part of implementation tasks, following `AGENTS.md`.
- Leave unrelated local drift untouched unless the task explicitly owns that file.

---

## File Structure

Create these backend files:

- `backend/app/api/chat.py`: thin FastAPI route for `POST /chat`.
- `backend/app/schemas/chat.py`: API request/response schemas.
- `backend/app/agents/__init__.py`: package marker.
- `backend/app/agents/planner.py`: provider-neutral planning dataclasses and protocol.
- `backend/app/agents/tool_registry.py`: tool registration, argument validation, dispatch.
- `backend/app/agents/trace.py`: trace entry dataclasses and recorder.
- `backend/app/agents/memory.py`: memory repository and memory snapshot helpers.
- `backend/app/agents/answer_writer.py`: final response writer from tool outputs.
- `backend/app/agents/citation_verifier.py`: citation support classifier.
- `backend/app/agents/orchestrator.py`: agent loop.
- `backend/app/providers/__init__.py`: package marker.
- `backend/app/providers/azure_openai.py`: Azure OpenAI-compatible planner implementation.
- `backend/app/tools/__init__.py`: package marker.
- `backend/app/tools/filing_tools.py`: filing-analysis tool implementations.

Modify these backend files:

- `backend/app/db/models.py`: add `Conversation`, `ChatMessage`, `ResearchMemory`, and `AgentTrace` models.
- `backend/app/repositories/filings.py`: add read helpers for chunks and comparable filings.
- `backend/app/main.py`: include chat router.
- `backend/requirements.txt`: add the OpenAI Python dependency. Preserve the dependency pinning style chosen for the implementation branch.

Create or modify these backend tests:

- `backend/tests/test_agent_models.py`
- `backend/tests/test_tool_registry.py`
- `backend/tests/test_filing_tools.py`
- `backend/tests/test_planner.py`
- `backend/tests/test_orchestrator.py`
- `backend/tests/test_chat_api.py`

Modify these frontend files:

- `frontend/lib/types.ts`: add chat response, trace, memory, and verification types.
- `frontend/lib/api.ts`: add `sendChatMessage`.
- `frontend/components/research-workspace.tsx`: replace two-panel workflow with chat-first workspace.
- `frontend/components/chat-thread.tsx`: create chat thread component.
- `frontend/components/technical-trace-panel.tsx`: create trace panel.
- `frontend/components/memory-panel.tsx`: create memory panel.
- `frontend/app/globals.css`: update layout styles.

Update relevant SDLC docs during the tasks that change behavior:

- `docs/02_requirements/01_functional_requirements.md`
- `docs/02_requirements/05_acceptance_criteria.md`
- `docs/04_solution_architecture/01_architecture_overview.md`
- `docs/05_technical_design/01_backend_design.md`
- `docs/05_technical_design/02_frontend_design.md`
- `docs/05_technical_design/03_database_design.md`
- `docs/05_technical_design/04_api_contract.md`
- `docs/08_implementation/03_implementation_log.md`
- `docs/09_testing/03_test_cases.md`
- `docs/11_maintenance/04_operations_runbook.md`

---

### Task 1: Chat API Schemas and Agent Planning Contracts

**Files:**
- Create: `backend/app/schemas/chat.py`
- Create: `backend/app/agents/__init__.py`
- Create: `backend/app/agents/planner.py`
- Test: `backend/tests/test_planner.py`

**Interfaces:**
- Produces: `ChatRequest`, `ChatResponse`, `ChatCitation`, `ChatVerification`, `ChatTraceEntry`, `ChatMemorySnapshot`.
- Produces: `ToolCall`, `PlannerRequest`, `PlannerDecision`, `Planner` protocol, `FakePlanner`.
- Consumes: existing Pydantic and dataclasses only.

- [ ] **Step 1: Write failing planner contract tests**

Create `backend/tests/test_planner.py`:

```python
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
```

- [ ] **Step 2: Run planner tests to verify failure**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_planner.py -v
```

Expected: fail with `ModuleNotFoundError: No module named 'app.agents'`.

- [ ] **Step 3: Add chat response schemas**

Create `backend/app/schemas/chat.py`:

```python
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    conversation_id: str | None = None
    message: str = Field(min_length=1)


class ChatCitation(BaseModel):
    chunk_id: int
    section_name: str
    source_url: str


class ChatVerification(BaseModel):
    status: str
    warnings: list[str]


class ChatTraceEntry(BaseModel):
    step_index: int
    step_type: str
    name: str
    status: str
    input_json: dict[str, object] = Field(default_factory=dict)
    output_json: dict[str, object] = Field(default_factory=dict)
    duration_ms: int = 0


class ChatMemorySnapshot(BaseModel):
    ticker: str | None = None
    company_name: str | None = None
    selected_filing_ids: list[int] = Field(default_factory=list)
    selected_years: list[int] = Field(default_factory=list)
    selected_sections: list[str] = Field(default_factory=list)
    last_tool_name: str | None = None
    last_retrieved_chunk_ids: list[int] = Field(default_factory=list)
    unresolved_question: str | None = None


class ChatResponse(BaseModel):
    conversation_id: str
    assistant_message: str
    citations: list[ChatCitation]
    verification: ChatVerification
    technical_trace: list[ChatTraceEntry]
    memory: ChatMemorySnapshot
    limitations: list[str]
```

- [ ] **Step 4: Add planner abstractions**

Create `backend/app/agents/__init__.py`:

```python
"""Agent orchestration package."""
```

Create `backend/app/agents/planner.py`:

```python
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class ToolDefinition:
    name: str
    description: str
    parameters: dict[str, object]


@dataclass(frozen=True)
class ToolCall:
    tool_name: str
    arguments: dict[str, object]


@dataclass(frozen=True)
class PlannerRequest:
    conversation_id: str
    user_message: str
    memory: dict[str, object]
    tools: list[ToolDefinition]
    tool_results: list[dict[str, object]] = field(default_factory=list)


@dataclass(frozen=True)
class PlannerDecision:
    decision_type: str
    tool_call: ToolCall | None = None
    message: str = ""

    @classmethod
    def tool(cls, tool_call: ToolCall) -> "PlannerDecision":
        return cls(decision_type="tool_call", tool_call=tool_call)

    @classmethod
    def final_answer(cls, message: str) -> "PlannerDecision":
        return cls(decision_type="final_answer", message=message)

    @classmethod
    def clarification(cls, message: str) -> "PlannerDecision":
        return cls(decision_type="clarification", message=message)

    @classmethod
    def unsupported(cls, message: str) -> "PlannerDecision":
        return cls(decision_type="unsupported", message=message)


class Planner(Protocol):
    def plan_next_step(self, request: PlannerRequest) -> PlannerDecision:
        """Return the next planner decision for an agent turn."""


class FakePlanner:
    def __init__(self, decisions: list[PlannerDecision]) -> None:
        self._decisions = list(decisions)

    def plan_next_step(self, request: PlannerRequest) -> PlannerDecision:
        if not self._decisions:
            return PlannerDecision.unsupported("No planner decision was configured.")
        return self._decisions.pop(0)
```

- [ ] **Step 5: Run planner tests to verify pass**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_planner.py -v
```

Expected: `2 passed`.

- [ ] **Step 6: Commit Task 1**

```powershell
cd D:\new-project
git add backend/app/schemas/chat.py backend/app/agents/__init__.py backend/app/agents/planner.py backend/tests/test_planner.py
git commit -m "feat: add chat schemas and planner contracts"
```

---

### Task 2: Persistent Conversation Memory Models

**Files:**
- Modify: `backend/app/db/models.py`
- Create: `backend/app/agents/memory.py`
- Test: `backend/tests/test_agent_models.py`

**Interfaces:**
- Consumes: SQLAlchemy `Session`, existing `Base`.
- Produces: `Conversation`, `ChatMessage`, `ResearchMemory`, `AgentTrace`.
- Produces: `ConversationMemoryStore.get_or_create_conversation`, `append_message`, `get_memory_snapshot`, `update_memory`.

- [ ] **Step 1: Write failing persistence tests**

Create `backend/tests/test_agent_models.py`:

```python
from sqlalchemy import select

from app.agents.memory import ConversationMemoryStore
from app.db.models import AgentTrace, ChatMessage, Conversation, ResearchMemory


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
    conversation = Conversation(title="Trace test", status="active")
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
```

- [ ] **Step 2: Run model tests to verify failure**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_agent_models.py -v
```

Expected: fail because `Conversation`, `ChatMessage`, `ResearchMemory`, `AgentTrace`, or `ConversationMemoryStore` are missing.

- [ ] **Step 3: Add memory models**

Modify `backend/app/db/models.py` by adding imports:

```python
from sqlalchemy import JSON, DateTime, ForeignKey, Text, func
```

Then append these models after `QueryLog`:

```python
class Conversation(Base):
    __tablename__ = "conversations"

    id: Mapped[str] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(default="Filing research chat")
    status: Mapped[str] = mapped_column(default="active")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())
    messages: Mapped[list["ChatMessage"]] = relationship(back_populates="conversation")
    memory: Mapped["ResearchMemory"] = relationship(back_populates="conversation")
    traces: Mapped[list["AgentTrace"]] = relationship(back_populates="conversation")


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id: Mapped[int] = mapped_column(primary_key=True)
    conversation_id: Mapped[str] = mapped_column(ForeignKey("conversations.id"), index=True)
    role: Mapped[str]
    content: Mapped[str] = mapped_column(Text)
    metadata_json: Mapped[dict[str, object]] = mapped_column(JSON, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    conversation: Mapped[Conversation] = relationship(back_populates="messages")


class ResearchMemory(Base):
    __tablename__ = "research_memory"

    conversation_id: Mapped[str] = mapped_column(ForeignKey("conversations.id"), primary_key=True)
    ticker: Mapped[str | None]
    company_name: Mapped[str | None]
    selected_filing_ids: Mapped[list[int]] = mapped_column(JSON, default=list)
    selected_years: Mapped[list[int]] = mapped_column(JSON, default=list)
    selected_sections: Mapped[list[str]] = mapped_column(JSON, default=list)
    last_tool_name: Mapped[str | None]
    last_retrieved_chunk_ids: Mapped[list[int]] = mapped_column(JSON, default=list)
    unresolved_question: Mapped[str | None]
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())
    conversation: Mapped[Conversation] = relationship(back_populates="memory")


class AgentTrace(Base):
    __tablename__ = "agent_traces"

    id: Mapped[int] = mapped_column(primary_key=True)
    conversation_id: Mapped[str] = mapped_column(ForeignKey("conversations.id"), index=True)
    message_id: Mapped[int | None] = mapped_column(ForeignKey("chat_messages.id"), nullable=True)
    step_index: Mapped[int]
    step_type: Mapped[str]
    name: Mapped[str]
    input_json: Mapped[dict[str, object]] = mapped_column(JSON, default=dict)
    output_json: Mapped[dict[str, object]] = mapped_column(JSON, default=dict)
    status: Mapped[str]
    duration_ms: Mapped[int] = mapped_column(default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    conversation: Mapped[Conversation] = relationship(back_populates="traces")
```

- [ ] **Step 4: Add memory store**

Create `backend/app/agents/memory.py`:

```python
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

    def append_message(self, conversation_id: str, role: str, content: str, metadata: dict[str, object] | None = None) -> ChatMessage:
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
```

- [ ] **Step 5: Run model tests to verify pass**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_agent_models.py -v
```

Expected: `2 passed`.

- [ ] **Step 6: Commit Task 2**

```powershell
cd D:\new-project
git add backend/app/db/models.py backend/app/agents/memory.py backend/tests/test_agent_models.py
git commit -m "feat: persist conversation memory"
```

---

### Task 3: Tool Registry and Focused Filing Tools

**Files:**
- Create: `backend/app/agents/tool_registry.py`
- Create: `backend/app/tools/__init__.py`
- Create: `backend/app/tools/filing_tools.py`
- Modify: `backend/app/repositories/filings.py`
- Test: `backend/tests/test_tool_registry.py`
- Test: `backend/tests/test_filing_tools.py`

**Interfaces:**
- Consumes: `ToolDefinition` from `app.agents.planner`.
- Produces: `ToolRegistry.register`, `ToolRegistry.run`, `ToolExecutionResult`, `build_filing_tool_registry`.
- Produces filing tools named `search_filing`, `answer_with_citations`, `compare_risk_factors`, `summarize_section`, `explain_citation`.

- [ ] **Step 1: Write failing registry tests**

Create `backend/tests/test_tool_registry.py`:

```python
import pytest
from pydantic import BaseModel, Field

from app.agents.tool_registry import ToolRegistry, UnknownToolError, ToolValidationError


class EchoArgs(BaseModel):
    text: str = Field(min_length=1)


def test_tool_registry_runs_registered_tool() -> None:
    registry = ToolRegistry()
    registry.register("echo", "Echo text", EchoArgs, lambda args: {"echo": args.text})

    result = registry.run("echo", {"text": "hello"})

    assert result.tool_name == "echo"
    assert result.output == {"echo": "hello"}


def test_tool_registry_rejects_unknown_tool() -> None:
    registry = ToolRegistry()

    with pytest.raises(UnknownToolError):
        registry.run("missing", {})


def test_tool_registry_rejects_invalid_arguments() -> None:
    registry = ToolRegistry()
    registry.register("echo", "Echo text", EchoArgs, lambda args: {"echo": args.text})

    with pytest.raises(ToolValidationError):
        registry.run("echo", {"text": ""})
```

- [ ] **Step 2: Write failing filing tool tests**

Create `backend/tests/test_filing_tools.py`:

```python
from app.tools.filing_tools import build_filing_tool_registry
from app.db.models import Company, DocumentChunk, Filing


def seed_aapl_filings(session) -> None:
    company = Company(ticker="AAPL", name="Apple Inc.")
    session.add(company)
    session.flush()

    filing_2022 = Filing(
        company_id=company.id,
        filing_type="10-K",
        fiscal_year=2022,
        filing_date="2022-10-28",
        accession_number="aapl-2022",
        source_url="sample-data/filings/AAPL-2022-10K-risk-factors.txt",
        status="ready",
    )
    filing_2023 = Filing(
        company_id=company.id,
        filing_type="10-K",
        fiscal_year=2023,
        filing_date="2023-11-03",
        accession_number="aapl-2023",
        source_url="sample-data/filings/AAPL-2023-10K-risk-factors.txt",
        status="ready",
    )
    session.add_all([filing_2022, filing_2023])
    session.flush()

    session.add_all(
        [
            DocumentChunk(
                filing_id=filing_2022.id,
                section_name="Risk Factors",
                chunk_index=0,
                text="Supply chain disruption and regulation may affect results.",
                embedding_json="[]",
            ),
            DocumentChunk(
                filing_id=filing_2023.id,
                section_name="Risk Factors",
                chunk_index=0,
                text="Artificial intelligence regulation and supply chain disruption may affect results.",
                embedding_json="[]",
            ),
        ]
    )
    session.commit()


def test_search_filing_returns_relevant_chunks(sqlite_session) -> None:
    seed_aapl_filings(sqlite_session)
    registry = build_filing_tool_registry(sqlite_session)

    result = registry.run(
        "search_filing",
        {"ticker": "AAPL", "query": "artificial intelligence regulation", "fiscal_year": 2023},
    )

    assert result.output["memory_updates"]["ticker"] == "AAPL"
    assert result.output["chunks"][0]["section_name"] == "Risk Factors"
    assert "Artificial intelligence" in result.output["chunks"][0]["text"]


def test_compare_risk_factors_returns_added_theme(sqlite_session) -> None:
    seed_aapl_filings(sqlite_session)
    registry = build_filing_tool_registry(sqlite_session)

    result = registry.run(
        "compare_risk_factors",
        {"ticker": "AAPL", "base_year": 2022, "comparison_year": 2023},
    )

    themes = result.output["themes"]

    assert any(theme["theme"] == "artificial intelligence" for theme in themes)
    assert result.output["memory_updates"]["selected_years"] == [2022, 2023]
```

- [ ] **Step 3: Run tool tests to verify failure**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_tool_registry.py tests/test_filing_tools.py -v
```

Expected: fail because registry and tools do not exist.

- [ ] **Step 4: Add repository read helpers**

Append to `backend/app/repositories/filings.py`:

```python
def list_chunks_for_filing(session: Session, filing_id: int) -> list[DocumentChunk]:
    return list(
        session.scalars(
            select(DocumentChunk)
            .where(DocumentChunk.filing_id == filing_id)
            .order_by(DocumentChunk.chunk_index)
        )
    )


def find_filing_by_ticker_year(session: Session, ticker: str, fiscal_year: int, filing_type: str | None = None) -> Filing | None:
    statement = (
        select(Filing)
        .join(Company)
        .where(Company.ticker == ticker.upper())
        .where(Filing.fiscal_year == fiscal_year)
    )
    if filing_type is not None:
        statement = statement.where(Filing.filing_type == filing_type)
    return session.scalar(statement.order_by(Filing.filing_date.desc()))


def search_chunks(
    session: Session,
    ticker: str,
    query: str,
    fiscal_year: int | None = None,
    section_name: str | None = None,
    limit: int = 5,
) -> list[DocumentChunk]:
    statement = select(DocumentChunk).join(Filing).join(Company).where(Company.ticker == ticker.upper())
    if fiscal_year is not None:
        statement = statement.where(Filing.fiscal_year == fiscal_year)
    if section_name is not None:
        statement = statement.where(DocumentChunk.section_name == section_name)

    chunks = list(session.scalars(statement))
    query_terms = {term.lower().strip(".,;:()") for term in query.split() if len(term) > 2}

    def score(chunk: DocumentChunk) -> float:
        text_terms = {term.lower().strip(".,;:()") for term in chunk.text.split()}
        if not query_terms:
            return 0.0
        return len(query_terms & text_terms) / len(query_terms)

    return sorted(chunks, key=score, reverse=True)[:limit]
```

- [ ] **Step 5: Add tool registry**

Create `backend/app/agents/tool_registry.py`:

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from pydantic import BaseModel, ValidationError

from app.agents.planner import ToolDefinition


class UnknownToolError(ValueError):
    pass


class ToolValidationError(ValueError):
    pass


@dataclass(frozen=True)
class RegisteredTool:
    name: str
    description: str
    args_model: type[BaseModel]
    handler: Callable[[BaseModel], dict[str, object]]


@dataclass(frozen=True)
class ToolExecutionResult:
    tool_name: str
    output: dict[str, object]


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, RegisteredTool] = {}

    def register(
        self,
        name: str,
        description: str,
        args_model: type[BaseModel],
        handler: Callable[[BaseModel], dict[str, object]],
    ) -> None:
        self._tools[name] = RegisteredTool(name, description, args_model, handler)

    def definitions(self) -> list[ToolDefinition]:
        return [
            ToolDefinition(
                name=tool.name,
                description=tool.description,
                parameters=tool.args_model.model_json_schema(),
            )
            for tool in self._tools.values()
        ]

    def run(self, name: str, arguments: dict[str, object]) -> ToolExecutionResult:
        tool = self._tools.get(name)
        if tool is None:
            raise UnknownToolError(f"Unknown tool: {name}")
        try:
            parsed_args = tool.args_model.model_validate(arguments)
        except ValidationError as exc:
            raise ToolValidationError(str(exc)) from exc
        return ToolExecutionResult(tool_name=name, output=tool.handler(parsed_args))
```

- [ ] **Step 6: Add filing tools**

Create `backend/app/tools/__init__.py`:

```python
"""Registered agent tools."""
```

Create `backend/app/tools/filing_tools.py`:

```python
from __future__ import annotations

from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.agents.tool_registry import ToolRegistry
from app.repositories.filings import find_filing_by_ticker_year, list_chunks_for_filing, search_chunks
from app.services.comparison import compare_risk_factors as compare_risk_factor_chunks
from app.services.qa import answer_question
from app.services.retrieval import RetrievedChunk, score_text


class SearchFilingArgs(BaseModel):
    ticker: str = Field(min_length=1)
    query: str = Field(min_length=1)
    fiscal_year: int | None = None
    section_name: str | None = None


class CompareRiskFactorsArgs(BaseModel):
    ticker: str = Field(min_length=1)
    base_year: int
    comparison_year: int


class SummarizeSectionArgs(BaseModel):
    ticker: str = Field(min_length=1)
    fiscal_year: int
    section_name: str = Field(min_length=1)


class ExplainCitationArgs(BaseModel):
    chunk_id: int
    claim: str = Field(min_length=1)


class AnswerWithCitationsArgs(BaseModel):
    question: str = Field(min_length=1)
    chunks: list[dict[str, object]]


def _chunk_to_retrieved(chunk, score: float = 1.0) -> RetrievedChunk:
    return RetrievedChunk(
        chunk_id=chunk.id,
        filing_id=chunk.filing_id,
        section_name=chunk.section_name,
        text=chunk.text,
        source_url=chunk.filing.source_url if chunk.filing is not None else "",
        score=score,
    )


def build_filing_tool_registry(session: Session) -> ToolRegistry:
    registry = ToolRegistry()

    def search_filing(args: SearchFilingArgs) -> dict[str, object]:
        chunks = search_chunks(
            session,
            ticker=args.ticker,
            query=args.query,
            fiscal_year=args.fiscal_year,
            section_name=args.section_name,
        )
        retrieved = [_chunk_to_retrieved(chunk, score_text(args.query, chunk.text)) for chunk in chunks]
        return {
            "chunks": [chunk.__dict__ for chunk in retrieved],
            "memory_updates": {
                "ticker": args.ticker.upper(),
                "selected_years": [args.fiscal_year] if args.fiscal_year is not None else [],
                "selected_sections": [args.section_name] if args.section_name is not None else [],
                "last_tool_name": "search_filing",
                "last_retrieved_chunk_ids": [chunk.chunk_id for chunk in retrieved],
            },
        }

    def answer_with_citations(args: AnswerWithCitationsArgs) -> dict[str, object]:
        chunks = [RetrievedChunk(**chunk) for chunk in args.chunks]
        answer = answer_question(args.question, chunks)
        return {
            "answer": answer.answer,
            "citations": [citation.__dict__ for citation in answer.citations],
            "confidence": answer.confidence,
            "limitations": answer.limitations,
            "memory_updates": {"last_tool_name": "answer_with_citations"},
        }

    def compare_risk_factors(args: CompareRiskFactorsArgs) -> dict[str, object]:
        base_filing = find_filing_by_ticker_year(session, args.ticker, args.base_year, "10-K")
        comparison_filing = find_filing_by_ticker_year(session, args.ticker, args.comparison_year, "10-K")
        if base_filing is None or comparison_filing is None:
            return {
                "themes": [],
                "limitations": ["Comparable filings were not found."],
                "memory_updates": {
                    "ticker": args.ticker.upper(),
                    "selected_years": [args.base_year, args.comparison_year],
                    "last_tool_name": "compare_risk_factors",
                },
            }

        base_chunks = [_chunk_to_retrieved(chunk) for chunk in list_chunks_for_filing(session, base_filing.id)]
        comparison_chunks = [_chunk_to_retrieved(chunk) for chunk in list_chunks_for_filing(session, comparison_filing.id)]
        themes = compare_risk_factor_chunks(base_chunks, comparison_chunks)
        citation_ids = [citation.chunk_id for theme in themes for citation in theme.citations]
        return {
            "themes": [
                {
                    "theme": theme.theme,
                    "classification": theme.classification,
                    "summary": theme.summary,
                    "citations": [citation.__dict__ for citation in theme.citations],
                }
                for theme in themes
            ],
            "limitations": [],
            "memory_updates": {
                "ticker": args.ticker.upper(),
                "selected_filing_ids": [base_filing.id, comparison_filing.id],
                "selected_years": [args.base_year, args.comparison_year],
                "selected_sections": ["Risk Factors"],
                "last_tool_name": "compare_risk_factors",
                "last_retrieved_chunk_ids": citation_ids,
            },
        }

    def summarize_section(args: SummarizeSectionArgs) -> dict[str, object]:
        filing = find_filing_by_ticker_year(session, args.ticker, args.fiscal_year)
        if filing is None:
            return {"summary": "", "citations": [], "limitations": ["Filing was not found."], "memory_updates": {}}
        chunks = [chunk for chunk in list_chunks_for_filing(session, filing.id) if chunk.section_name == args.section_name]
        citations = [{"chunk_id": chunk.id, "section_name": chunk.section_name, "source_url": filing.source_url} for chunk in chunks[:3]]
        first_sentence = chunks[0].text.split(".")[0].strip() if chunks else ""
        return {
            "summary": first_sentence,
            "citations": citations,
            "limitations": [] if chunks else ["Section chunks were not found."],
            "memory_updates": {
                "ticker": args.ticker.upper(),
                "selected_filing_ids": [filing.id],
                "selected_years": [args.fiscal_year],
                "selected_sections": [args.section_name],
                "last_tool_name": "summarize_section",
                "last_retrieved_chunk_ids": [citation["chunk_id"] for citation in citations],
            },
        }

    def explain_citation(args: ExplainCitationArgs) -> dict[str, object]:
        return {
            "explanation": f"Chunk {args.chunk_id} is cited because it contains evidence related to: {args.claim}",
            "citations": [{"chunk_id": args.chunk_id, "section_name": "Referenced chunk", "source_url": ""}],
            "limitations": [],
            "memory_updates": {"last_tool_name": "explain_citation"},
        }

    registry.register("search_filing", "Retrieve relevant filing chunks.", SearchFilingArgs, search_filing)
    registry.register("answer_with_citations", "Answer a question using retrieved chunks.", AnswerWithCitationsArgs, answer_with_citations)
    registry.register("compare_risk_factors", "Compare risk factors across two fiscal years.", CompareRiskFactorsArgs, compare_risk_factors)
    registry.register("summarize_section", "Summarize a filing section.", SummarizeSectionArgs, summarize_section)
    registry.register("explain_citation", "Explain why a citation supports a claim.", ExplainCitationArgs, explain_citation)
    return registry
```

- [ ] **Step 7: Run tool tests to verify pass**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_tool_registry.py tests/test_filing_tools.py -v
```

Expected: all tests pass.

- [ ] **Step 8: Commit Task 3**

```powershell
cd D:\new-project
git add backend/app/agents/tool_registry.py backend/app/tools/__init__.py backend/app/tools/filing_tools.py backend/app/repositories/filings.py backend/tests/test_tool_registry.py backend/tests/test_filing_tools.py
git commit -m "feat: add filing agent tools"
```

---

### Task 4: Trace Recorder, Answer Writer, and Citation Verifier

**Files:**
- Create: `backend/app/agents/trace.py`
- Create: `backend/app/agents/answer_writer.py`
- Create: `backend/app/agents/citation_verifier.py`
- Test: `backend/tests/test_orchestrator.py`

**Interfaces:**
- Produces: `TraceRecorder.record`, `TraceRecorder.entries`.
- Produces: `AnswerWriter.write(tool_results) -> WrittenAnswer`.
- Produces: `CitationVerifier.verify(answer) -> VerificationResult`.

- [ ] **Step 1: Write failing writer/verifier tests**

Create `backend/tests/test_orchestrator.py` with these initial tests:

```python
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
```

- [ ] **Step 2: Run tests to verify failure**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_orchestrator.py -v
```

Expected: fail because writer, verifier, and trace modules are missing.

- [ ] **Step 3: Add trace recorder**

Create `backend/app/agents/trace.py`:

```python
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
```

- [ ] **Step 4: Add answer writer**

Create `backend/app/agents/answer_writer.py`:

```python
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
                summary_parts.append(f"{theme['classification']}: {theme['theme']} - {theme['summary']}")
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

        return WrittenAnswer(message=" ".join(summary_parts), citations=unique_citations, limitations=limitations)
```

- [ ] **Step 5: Add citation verifier**

Create `backend/app/agents/citation_verifier.py`:

```python
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class VerificationResult:
    status: str
    warnings: list[str]


class CitationVerifier:
    def verify(self, answer: str, citations: list[dict[str, object]]) -> VerificationResult:
        if not citations:
            return VerificationResult(status="unsupported", warnings=["No citations were returned for the answer."])
        if len(answer.split()) > 80 and len(citations) == 1:
            return VerificationResult(
                status="partially_supported",
                warnings=["The answer is broad but has only one citation."],
            )
        return VerificationResult(status="supported", warnings=[])
```

- [ ] **Step 6: Run writer/verifier/trace tests to verify pass**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_orchestrator.py -v
```

Expected: tests in this file pass.

- [ ] **Step 7: Commit Task 4**

```powershell
cd D:\new-project
git add backend/app/agents/trace.py backend/app/agents/answer_writer.py backend/app/agents/citation_verifier.py backend/tests/test_orchestrator.py
git commit -m "feat: add agent trace writer and verifier"
```

---

### Task 5: Agent Orchestrator

**Files:**
- Create: `backend/app/agents/orchestrator.py`
- Modify: `backend/tests/test_orchestrator.py`

**Interfaces:**
- Consumes: `Planner`, `ToolRegistry`, `ConversationMemoryStore`, `AnswerWriter`, `CitationVerifier`, `TraceRecorder`.
- Produces: `AgentOrchestrator.run(conversation_id: str | None, message: str) -> ChatResponse`.

- [ ] **Step 1: Add failing orchestrator integration test**

Append to `backend/tests/test_orchestrator.py`:

```python
from app.agents.answer_writer import AnswerWriter
from app.agents.citation_verifier import CitationVerifier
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
```

- [ ] **Step 2: Run orchestrator test to verify failure**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_orchestrator.py::test_orchestrator_runs_planned_tool_and_persists_memory -v
```

Expected: fail because `app.agents.orchestrator` is missing.

- [ ] **Step 3: Implement orchestrator**

Create `backend/app/agents/orchestrator.py`:

```python
from __future__ import annotations

from app.agents.answer_writer import AnswerWriter
from app.agents.citation_verifier import CitationVerifier
from app.agents.memory import ConversationMemoryStore
from app.agents.planner import Planner, PlannerRequest
from app.agents.tool_registry import ToolRegistry, ToolValidationError, UnknownToolError
from app.agents.trace import TraceRecorder
from app.schemas.chat import ChatCitation, ChatMemorySnapshot, ChatResponse, ChatTraceEntry, ChatVerification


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
        user_message = self.memory_store.append_message(conversation.id, "user", message)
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
                result = self.tool_registry.run(decision.tool_call.tool_name, decision.tool_call.arguments)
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
            memory = self.memory_store.update_memory(conversation.id, {"unresolved_question": decision.message})
            tool_results.append({"tool_name": "clarification", "output": {"answer": decision.message, "citations": [], "limitations": []}})
        elif decision.decision_type in {"unsupported", "final_answer"}:
            tool_results.append({"tool_name": decision.decision_type, "output": {"answer": decision.message, "citations": [], "limitations": []}})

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
```

- [ ] **Step 4: Run orchestrator tests to verify pass**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_orchestrator.py -v
```

Expected: all orchestrator-related tests pass.

- [ ] **Step 5: Commit Task 5**

```powershell
cd D:\new-project
git add backend/app/agents/orchestrator.py backend/tests/test_orchestrator.py
git commit -m "feat: add agent orchestrator"
```

---

### Task 6: Azure OpenAI-Compatible Planner Provider

**Files:**
- Create: `backend/app/providers/__init__.py`
- Create: `backend/app/providers/azure_openai.py`
- Modify: `backend/requirements.txt`
- Modify: `backend/app/core/config.py`
- Test: `backend/tests/test_planner.py`

**Interfaces:**
- Consumes: `PlannerRequest`, `PlannerDecision`, `ToolCall`.
- Produces: `AzureOpenAIPlanner.plan_next_step`.
- Produces: `build_default_planner(settings)`.
- Dependency: `openai` Python package.

- [ ] **Step 1: Add failing Azure planner unit test with fake client**

Append to `backend/tests/test_planner.py`:

```python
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
```

- [ ] **Step 2: Run Azure planner test to verify failure**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_planner.py::test_azure_openai_planner_maps_tool_call_to_internal_decision -v
```

Expected: fail because provider module is missing.

- [ ] **Step 3: Add OpenAI dependency and planner settings**

Edit `backend/requirements.txt`. Preserve the dependency style used in the implementation branch. For the pinned Milestone 1 dependency style, add:

```text
openai==2.11.0
```

For an intentionally unpinned dependency style, add:

```text
openai
```

Do not change unrelated dependencies in this task.

Modify `backend/app/core/config.py` so the `Settings` class includes a planner provider switch:

```python
agent_planner_provider: str = "azure_openai"
```

- [ ] **Step 4: Add Azure OpenAI planner provider**

Create `backend/app/providers/__init__.py`:

```python
"""Model provider integrations."""
```

Create `backend/app/providers/azure_openai.py`:

```python
from __future__ import annotations

import json
from typing import Any

from openai import AzureOpenAI

from app.agents.planner import FakePlanner
from app.agents.planner import PlannerDecision, PlannerRequest, ToolCall
from app.core.config import Settings


class AzureOpenAIPlanner:
    def __init__(self, client: Any, deployment_name: str) -> None:
        self.client = client
        self.deployment_name = deployment_name

    def plan_next_step(self, request: PlannerRequest) -> PlannerDecision:
        tools = [
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.parameters,
                },
            }
            for tool in request.tools
        ]
        completion = self.client.chat.completions.create(
            model=self.deployment_name,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a financial filing analyst planner. "
                        "Choose one registered tool when evidence is needed. "
                        "Ask for clarification when ticker, years, or filing context are ambiguous."
                    ),
                },
                {
                    "role": "user",
                    "content": request.user_message,
                },
            ],
            tools=tools,
            tool_choice="auto",
        )
        message = completion.choices[0].message
        tool_calls = getattr(message, "tool_calls", None) or []
        if tool_calls:
            function = tool_calls[0].function
            return PlannerDecision.tool(
                ToolCall(
                    tool_name=function.name,
                    arguments=json.loads(function.arguments or "{}"),
                )
            )
        content = getattr(message, "content", None) or ""
        if content.strip():
            return PlannerDecision.final_answer(content.strip())
        return PlannerDecision.unsupported("The planner returned no tool call or final answer.")


def build_default_planner(settings: Settings):
    if settings.agent_planner_provider != "azure_openai":
        return FakePlanner([PlannerDecision.unsupported("Configured planner provider is not supported.")])
    if not settings.azure_openai_endpoint or not settings.azure_openai_api_key or not settings.azure_openai_chat_deployment:
        return FakePlanner([PlannerDecision.unsupported("Azure OpenAI planner credentials are not configured.")])

    client = AzureOpenAI(
        azure_endpoint=settings.azure_openai_endpoint,
        api_key=settings.azure_openai_api_key,
        api_version=settings.azure_openai_api_version,
    )
    return AzureOpenAIPlanner(client=client, deployment_name=settings.azure_openai_chat_deployment)
```

- [ ] **Step 5: Run planner tests to verify pass**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_planner.py -v
```

Expected: all planner tests pass.

- [ ] **Step 6: Commit Task 6**

```powershell
cd D:\new-project
git add backend/app/providers/__init__.py backend/app/providers/azure_openai.py backend/app/core/config.py backend/requirements.txt backend/tests/test_planner.py
git commit -m "feat: add azure openai planner adapter"
```

---

### Task 7: Chat API Route

**Files:**
- Create: `backend/app/api/chat.py`
- Modify: `backend/app/main.py`
- Test: `backend/tests/test_chat_api.py`

**Interfaces:**
- Consumes: `ChatRequest`, `ChatResponse`.
- Produces: `POST /chat`.
- Uses `build_default_planner(settings)`, which returns Azure OpenAI-compatible planning when credentials are configured and a deterministic unsupported fake planner when credentials are absent.

- [ ] **Step 1: Write failing chat API test**

Create `backend/tests/test_chat_api.py`:

```python
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_chat_route_returns_agent_response_shape() -> None:
    response = client.post(
        "/chat",
        json={"conversation_id": None, "message": "Compare Apple AI risks between 2022 and 2023."},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["conversation_id"]
    assert "assistant_message" in payload
    assert "citations" in payload
    assert "verification" in payload
    assert "technical_trace" in payload
    assert "memory" in payload
    assert "limitations" in payload


def test_chat_route_allows_localhost_frontend_preflight() -> None:
    response = client.options(
        "/chat",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"
```

- [ ] **Step 2: Run chat API test to verify failure**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_chat_api.py -v
```

Expected: fail with `404 Not Found` for `/chat`.

- [ ] **Step 3: Add chat route**

Create `backend/app/api/chat.py`:

```python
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
def create_chat_turn(request: ChatRequest, session: Session = Depends(get_session)) -> ChatResponse:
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
```

- [ ] **Step 4: Include chat router**

Modify `backend/app/main.py`:

```python
from app.api.chat import router as chat_router
```

Then include the router:

```python
app.include_router(chat_router)
```

- [ ] **Step 5: Run chat API tests to verify pass**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest tests/test_chat_api.py -v
```

Expected: `2 passed`.

- [ ] **Step 6: Commit Task 7**

```powershell
cd D:\new-project
git add backend/app/api/chat.py backend/app/main.py backend/tests/test_chat_api.py
git commit -m "feat: add chat API route"
```

---

### Task 8: Frontend Chat Workspace

**Files:**
- Modify: `frontend/lib/types.ts`
- Modify: `frontend/lib/api.ts`
- Create: `frontend/components/chat-thread.tsx`
- Create: `frontend/components/technical-trace-panel.tsx`
- Create: `frontend/components/memory-panel.tsx`
- Modify: `frontend/components/research-workspace.tsx`
- Modify: `frontend/app/globals.css`

**Interfaces:**
- Consumes: `POST /chat` response fields.
- Produces: chat-first UI with answer, citations, technical trace, memory, loading, and error states.

- [ ] **Step 1: Add frontend chat types**

Modify `frontend/lib/types.ts` by appending:

```typescript
export type ChatVerification = {
  status: string;
  warnings: string[];
};

export type ChatTraceEntry = {
  step_index: number;
  step_type: string;
  name: string;
  status: string;
  input_json: Record<string, unknown>;
  output_json: Record<string, unknown>;
  duration_ms: number;
};

export type ChatMemorySnapshot = {
  ticker: string | null;
  company_name: string | null;
  selected_filing_ids: number[];
  selected_years: number[];
  selected_sections: string[];
  last_tool_name: string | null;
  last_retrieved_chunk_ids: number[];
  unresolved_question: string | null;
};

export type ChatResponse = {
  conversation_id: string;
  assistant_message: string;
  citations: Citation[];
  verification: ChatVerification;
  technical_trace: ChatTraceEntry[];
  memory: ChatMemorySnapshot;
  limitations: string[];
};

export type ChatTurn = {
  role: "user" | "assistant";
  content: string;
  response?: ChatResponse;
};
```

- [ ] **Step 2: Add chat API client**

Modify `frontend/lib/api.ts` imports:

```typescript
import type { AnswerResponse, ChatResponse, RiskComparisonResponse } from "./types";
```

Append:

```typescript
export async function sendChatMessage(conversationId: string | null, message: string): Promise<ChatResponse> {
  return requestJson<ChatResponse>("/chat", {
    conversation_id: conversationId,
    message,
  });
}
```

- [ ] **Step 3: Add chat thread component**

Create `frontend/components/chat-thread.tsx`:

```tsx
import type { ChatTurn } from "@/lib/types";

type ChatThreadProps = {
  turns: ChatTurn[];
};

export function ChatThread({ turns }: ChatThreadProps) {
  if (turns.length === 0) {
    return <p className="muted">No chat messages yet. Ask a filing research question to begin.</p>;
  }

  return (
    <div className="chat-thread" aria-label="Chat thread">
      {turns.map((turn, index) => (
        <article className={`chat-message ${turn.role}`} key={`${turn.role}-${index}`}>
          <div className="chat-role">{turn.role === "user" ? "User" : "Analyst agent"}</div>
          <p>{turn.content}</p>
          {turn.response ? (
            <div className="chat-evidence">
              <span className="pill">Verification: {turn.response.verification.status}</span>
              {turn.response.citations.length > 0 ? (
                <ul className="citation-list">
                  {turn.response.citations.map((citation) => (
                    <li key={`${citation.chunk_id}-${citation.source_url}`}>
                      <span className="pill">Chunk {citation.chunk_id}</span>
                      <span>{citation.section_name}</span>
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="muted">No citations returned.</p>
              )}
            </div>
          ) : null}
        </article>
      ))}
    </div>
  );
}
```

- [ ] **Step 4: Add technical trace panel**

Create `frontend/components/technical-trace-panel.tsx`:

```tsx
import type { ChatTraceEntry } from "@/lib/types";

type TechnicalTracePanelProps = {
  trace: ChatTraceEntry[];
};

export function TechnicalTracePanel({ trace }: TechnicalTracePanelProps) {
  return (
    <aside className="side-panel" aria-label="Technical trace">
      <h2>Technical trace</h2>
      {trace.length === 0 ? (
        <p className="muted">Trace appears after the first response.</p>
      ) : (
        <ol className="trace-list">
          {trace.map((entry) => (
            <li key={entry.step_index}>
              <strong>
                {entry.step_index}. {entry.step_type}: {entry.name}
              </strong>
              <span className="pill">{entry.status}</span>
              <pre>{JSON.stringify(entry.output_json, null, 2)}</pre>
            </li>
          ))}
        </ol>
      )}
    </aside>
  );
}
```

- [ ] **Step 5: Add memory panel**

Create `frontend/components/memory-panel.tsx`:

```tsx
import type { ChatMemorySnapshot } from "@/lib/types";

type MemoryPanelProps = {
  memory: ChatMemorySnapshot | null;
};

export function MemoryPanel({ memory }: MemoryPanelProps) {
  return (
    <aside className="side-panel" aria-label="Memory context">
      <h2>Memory context</h2>
      {!memory ? (
        <p className="muted">Memory context appears after a chat response.</p>
      ) : (
        <dl className="memory-list">
          <dt>Ticker</dt>
          <dd>{memory.ticker ?? "Not set"}</dd>
          <dt>Years</dt>
          <dd>{memory.selected_years.length ? memory.selected_years.join(", ") : "Not set"}</dd>
          <dt>Filings</dt>
          <dd>{memory.selected_filing_ids.length ? memory.selected_filing_ids.join(", ") : "Not set"}</dd>
          <dt>Last tool</dt>
          <dd>{memory.last_tool_name ?? "Not set"}</dd>
          <dt>Chunks</dt>
          <dd>{memory.last_retrieved_chunk_ids.length ? memory.last_retrieved_chunk_ids.join(", ") : "Not set"}</dd>
        </dl>
      )}
    </aside>
  );
}
```

- [ ] **Step 6: Replace research workspace with chat-first flow**

Replace `frontend/components/research-workspace.tsx` with:

```tsx
"use client";

import { FormEvent, useMemo, useState } from "react";
import { sendChatMessage } from "@/lib/api";
import type { ChatMemorySnapshot, ChatTraceEntry, ChatTurn } from "@/lib/types";
import { ChatThread } from "./chat-thread";
import { MemoryPanel } from "./memory-panel";
import { TechnicalTracePanel } from "./technical-trace-panel";

const DEFAULT_MESSAGE = "Compare Apple's AI risk language between 2022 and 2023.";

export function ResearchWorkspace() {
  const [conversationId, setConversationId] = useState<string | null>(null);
  const [message, setMessage] = useState(DEFAULT_MESSAGE);
  const [turns, setTurns] = useState<ChatTurn[]>([]);
  const [trace, setTrace] = useState<ChatTraceEntry[]>([]);
  const [memory, setMemory] = useState<ChatMemorySnapshot | null>(null);
  const [error, setError] = useState("");
  const [isPending, setIsPending] = useState(false);

  const ready = useMemo(() => message.trim().length > 0 && !isPending, [message, isPending]);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!ready) {
      return;
    }

    const userMessage = message.trim();
    setError("");
    setIsPending(true);
    setTurns((current) => [...current, { role: "user", content: userMessage }]);

    try {
      const response = await sendChatMessage(conversationId, userMessage);
      setConversationId(response.conversation_id);
      setTrace(response.technical_trace);
      setMemory(response.memory);
      setTurns((current) => [
        ...current,
        { role: "assistant", content: response.assistant_message, response },
      ]);
      setMessage("");
    } catch {
      setError("The chat request failed. Check the backend service and the API base URL.");
    } finally {
      setIsPending(false);
    }
  }

  return (
    <main className="workspace-shell">
      <header className="workspace-header">
        <div>
          <h1 className="workspace-title">Filing Analyst Chat</h1>
          <p className="workspace-subtitle">
            LLM-planned tool-using agent with citations, memory, and technical trace.
          </p>
        </div>
        <div className="workspace-meta" aria-label="Workspace context">
          <div>
            <strong>API base</strong>
            <span className="muted">{process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000"}</span>
          </div>
          <div>
            <strong>Backend contract</strong>
            <span className="muted">POST /chat</span>
          </div>
        </div>
      </header>

      {error ? (
        <div className="status error" role="alert">
          {error}
        </div>
      ) : null}

      <div className="chat-layout">
        <section className="chat-panel" aria-label="Analyst chat">
          <ChatThread turns={turns} />
          <form className="composer" onSubmit={handleSubmit}>
            <textarea value={message} onChange={(event) => setMessage(event.target.value)} />
            <button className="primary-button" type="submit" disabled={!ready}>
              {isPending ? "Thinking..." : "Send"}
            </button>
          </form>
        </section>

        <div className="agent-sidebars">
          <TechnicalTracePanel trace={trace} />
          <MemoryPanel memory={memory} />
        </div>
      </div>
    </main>
  );
}
```

- [ ] **Step 7: Add chat layout CSS**

Append to `frontend/app/globals.css`:

```css
.chat-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 360px;
  gap: 16px;
  align-items: start;
}

.chat-panel,
.side-panel {
  border: 1px solid var(--border);
  border-radius: 8px;
  background: var(--panel);
  padding: 16px;
}

.chat-thread {
  display: grid;
  gap: 12px;
  min-height: 360px;
}

.chat-message {
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 12px;
}

.chat-message.user {
  background: #f8fafc;
}

.chat-message.assistant {
  background: #f9fbf8;
}

.chat-role {
  font-size: 12px;
  font-weight: 700;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 6px;
}

.chat-evidence {
  display: grid;
  gap: 8px;
  margin-top: 12px;
}

.composer {
  display: grid;
  gap: 10px;
  margin-top: 16px;
}

.composer textarea {
  min-height: 96px;
}

.agent-sidebars {
  display: grid;
  gap: 16px;
}

.trace-list,
.memory-list {
  display: grid;
  gap: 10px;
}

.trace-list pre {
  overflow: auto;
  max-height: 180px;
  background: #0f172a;
  color: #e2e8f0;
  border-radius: 6px;
  padding: 8px;
  font-size: 12px;
}

.memory-list {
  grid-template-columns: 110px minmax(0, 1fr);
}

.memory-list dt {
  font-weight: 700;
}

@media (max-width: 900px) {
  .chat-layout {
    grid-template-columns: 1fr;
  }
}
```

- [ ] **Step 8: Run frontend build**

Run:

```powershell
cd D:\new-project\frontend
npm run build
```

Expected: build completes successfully.

- [ ] **Step 9: Commit Task 8**

```powershell
cd D:\new-project
git add frontend/lib/types.ts frontend/lib/api.ts frontend/components/chat-thread.tsx frontend/components/technical-trace-panel.tsx frontend/components/memory-panel.tsx frontend/components/research-workspace.tsx frontend/app/globals.css
git commit -m "feat: add chat-first analyst workspace"
```

---

### Task 9: SDLC Documentation Updates

**Files:**
- Modify: `docs/02_requirements/01_functional_requirements.md`
- Modify: `docs/02_requirements/05_acceptance_criteria.md`
- Modify: `docs/04_solution_architecture/01_architecture_overview.md`
- Modify: `docs/05_technical_design/01_backend_design.md`
- Modify: `docs/05_technical_design/02_frontend_design.md`
- Modify: `docs/05_technical_design/03_database_design.md`
- Modify: `docs/05_technical_design/04_api_contract.md`
- Modify: `docs/08_implementation/03_implementation_log.md`
- Modify: `docs/09_testing/03_test_cases.md`
- Modify: `docs/11_maintenance/04_operations_runbook.md`

**Interfaces:**
- Consumes: implemented behavior from Tasks 1-8.
- Produces: updated SDLC documentation aligned to code.

- [ ] **Step 1: Update functional requirements**

Add these rows to `docs/02_requirements/01_functional_requirements.md`:

```markdown
| FR-011 | The system shall provide a chat-first analyst endpoint for filing research requests. |
| FR-012 | The system shall let an LLM planner choose from registered filing tools. |
| FR-013 | The system shall persist chat messages and structured research context. |
| FR-014 | The system shall return a technical trace for planner, tool, writer, verifier, and memory steps. |
| FR-015 | The system shall verify whether final answers have citation support. |
```

- [ ] **Step 2: Update acceptance criteria**

Add these bullets to `docs/02_requirements/05_acceptance_criteria.md`:

```markdown
- Chat endpoint returns assistant answer, citations, verification status, technical trace, memory context, and limitations.
- Agent tool execution rejects unknown tools and invalid tool arguments.
- Conversation memory supports a follow-up question that reuses ticker and year context.
- Frontend renders chat thread, technical trace, memory context, citations, and error states.
```

- [ ] **Step 3: Update architecture and technical docs**

Add this section to `docs/04_solution_architecture/01_architecture_overview.md`:

```markdown
## Milestone 2 Agent Architecture

The chat agent uses an internal planner abstraction. `AgentOrchestrator` coordinates conversation memory, planner decisions, tool registry execution, answer writing, citation verification, and technical traces. Azure OpenAI-compatible planning is the default provider integration, while fake planners keep automated tests deterministic.
```

Add this section to `docs/05_technical_design/01_backend_design.md`:

```markdown
## Milestone 2 Backend Agent Design

`POST /chat` delegates to `AgentOrchestrator`. The orchestrator loads conversation memory, calls the configured planner, executes registered filing tools, writes a final answer, verifies citation support, persists messages and memory, and returns the technical trace.
```

Add this section to `docs/05_technical_design/02_frontend_design.md`:

```markdown
## Milestone 2 Chat Workspace

The frontend uses a chat-first workspace. The main pane renders user and assistant turns. The side panes render technical trace and structured memory context returned by `POST /chat`.
```

Add this section to `docs/05_technical_design/03_database_design.md`:

```markdown
## Milestone 2 Memory Tables

Milestone 2 adds conversations, chat messages, research memory, and agent traces. Chat messages preserve the full turn history. Research memory stores structured context such as ticker, selected years, selected filings, sections, last tool, retrieved chunk IDs, and unresolved clarification.
```

Add this section to `docs/05_technical_design/04_api_contract.md`:

```markdown
## POST /chat

Request fields: `conversation_id` and `message`.

Response fields: `conversation_id`, `assistant_message`, `citations`, `verification`, `technical_trace`, `memory`, and `limitations`.
```

- [ ] **Step 4: Update test and operations docs**

Add test cases to `docs/09_testing/03_test_cases.md`:

```markdown
| TC-AGENT-001 | Chat route response shape | Submit `POST /chat` with a natural-language filing request. | Response includes answer, citations, verification, trace, memory, and limitations. |
| TC-AGENT-002 | Tool validation | Planner returns an unknown tool. | Orchestrator rejects the tool and records the failure in trace. |
| TC-AGENT-003 | Memory follow-up | Ask a comparison question, then ask a follow-up without ticker or years. | Agent reuses structured memory context. |
```

Add runbook note to `docs/11_maintenance/04_operations_runbook.md`:

```markdown
## Chat Agent Verification

Use `POST /chat` to verify the Milestone 2 agent response shape. Live Azure OpenAI planner verification requires local provider credentials. Automated tests use fake planners for deterministic behavior.
```

- [ ] **Step 5: Update implementation log**

Append to `docs/08_implementation/03_implementation_log.md`:

```markdown
## 2026-06-29 Milestone 2 Agent Implementation

- Added chat-first agent architecture with planner abstraction, tool registry, memory, trace, answer writer, and verifier.
- Added `POST /chat`.
- Added chat-first frontend workspace.
- Automated tests use fake planners; Azure OpenAI live verification remains credential-dependent.
```

- [ ] **Step 6: Commit Task 9**

```powershell
cd D:\new-project
git add docs/02_requirements/01_functional_requirements.md docs/02_requirements/05_acceptance_criteria.md docs/04_solution_architecture/01_architecture_overview.md docs/05_technical_design/01_backend_design.md docs/05_technical_design/02_frontend_design.md docs/05_technical_design/03_database_design.md docs/05_technical_design/04_api_contract.md docs/08_implementation/03_implementation_log.md docs/09_testing/03_test_cases.md docs/11_maintenance/04_operations_runbook.md
git commit -m "docs: document analyst agent implementation"
```

---

### Task 10: Final Verification and Cleanup

**Files:**
- Modify: `docs/09_testing/05_test_summary.md`

**Interfaces:**
- Consumes: all prior tasks.
- Produces: verified Milestone 2 branch state.

- [ ] **Step 1: Run backend test suite**

Run:

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest -v
```

Expected: all backend tests pass, including existing 13 tests plus new agent tests.

- [ ] **Step 2: Run frontend build**

Run:

```powershell
cd D:\new-project\frontend
npm run build
```

Expected: Next.js build completes successfully.

- [ ] **Step 3: Check for forbidden scratch files and local drift**

Run:

```powershell
cd D:\new-project
git status --short
git ls-files .superpowers
```

Expected:

- No tracked `.superpowers` files.
- Only intentional implementation changes are staged or committed.
- Pre-existing local drift is either unchanged or explicitly resolved by the user.

- [ ] **Step 4: Update test summary**

Append to `docs/09_testing/05_test_summary.md`:

```markdown
## 2026-06-29 Milestone 2 Verification

- Backend tests: passed.
- Frontend build: passed.
- Docker Compose: verify manually when Docker daemon is available.
- Azure OpenAI live planner: verify only when credentials and deployment names are configured.
```

- [ ] **Step 5: Commit final verification docs**

```powershell
cd D:\new-project
git add docs/09_testing/05_test_summary.md
git commit -m "docs: record analyst agent verification"
```

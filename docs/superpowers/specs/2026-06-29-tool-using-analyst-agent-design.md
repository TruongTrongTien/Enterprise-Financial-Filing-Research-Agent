# Tool-Using Analyst Agent Design

## Purpose

Design Milestone 2 for the Enterprise Financial Filing Research Agent: a chat-first, LLM-planned, tool-using analyst agent with conversation memory, technical traces, citations, and verification.

Primary audience: implementer.

Content type: architecture and implementation design.

## Current Baseline

Milestone 1 delivered the project foundation:

- FastAPI backend with health, Q&A, and comparison route shells.
- SQLAlchemy data models for companies, filings, and document chunks.
- Service-layer chunking, ingestion, lexical retrieval scoring, Q&A, and risk comparison logic.
- Controlled AAPL sample filing text for 2022 and 2023 risk factors.
- Next.js frontend workspace for Q&A and year-over-year comparison.
- Docker Compose local runtime.
- SDLC documentation and operations runbook.

The current `/questions` and `/comparisons/risk-factors` routes are not yet connected to database-backed retrieval. Milestone 2 should replace that route-level limitation with a chat-first agent path.

## Final Product Direction

The final product should feel like a financial filing analyst chatbot. A user asks a natural-language question, and the backend agent chooses tools, retrieves evidence, compares filings when needed, writes a cited answer, verifies citation support, and records a technical trace.

Example user request:

```text
Compare Apple's AI risk language between 2022 and 2023.
```

Expected agent behavior:

1. Infer the request is a year-over-year risk comparison.
2. Infer ticker/company context when possible.
3. Choose one or more registered tools.
4. Run tools through validated Python code.
5. Write a final answer from tool results.
6. Verify that the answer is supported by citations.
7. Save chat turns and structured research context for follow-up questions.
8. Return the answer, citations, technical trace, memory updates, and limitations.

## Approved Product Decisions

| Topic | Decision |
| --- | --- |
| Agent style | Tool-using analyst agent |
| Tool selection | LLM chooses tools automatically from natural language |
| Context selection | Agent infers ticker, filings, years, and topic when possible |
| Trace style | Technical trace |
| Planning strategy | LLM-planned first |
| Provider architecture | Small internal planner abstraction |
| Default planner | Azure OpenAI-compatible planner |
| Conversation behavior | Include conversation memory from the beginning |
| Memory scope | Store chat messages and structured research context |
| Tool scope | Focused filing-analysis tool set first |
| Final response path | Separate answer writer and citation verifier |
| Streaming | Deferred beyond Milestone 2 |
| Vector memory | Deferred beyond Milestone 2 |

## Architecture Choice

Use an internal planner abstraction with Azure OpenAI-compatible tool calling as the default provider implementation.

```text
POST /chat
  -> AgentOrchestrator
      -> ConversationMemory
      -> Planner interface
          -> AzureOpenAIPlanner
          -> FakePlanner for tests
      -> ToolRegistry
      -> Filing tools
      -> AnswerWriter
      -> CitationVerifier
      -> TechnicalTrace
      -> Chat and memory persistence
```

The model plans. Python validates and executes. The backend must never execute arbitrary model output. It may execute only registered tools with schema-validated arguments.

## Alternative Approaches Considered

| Approach | Summary | Decision |
| --- | --- | --- |
| Thin LLM tool calling | Put Azure OpenAI tool-calling logic directly in one chat service. | Rejected because provider details would leak into orchestration and tests. |
| Internal planner abstraction | Use provider-neutral planner, orchestrator, registry, tools, memory, writer, verifier, and trace. | Selected because it gives production-style boundaries while still using model-native tool planning. |
| Full multi-agent system | Separate planner, retriever, analyst, verifier, and memory agents. | Deferred because it adds too much complexity before the first chat agent works. |

## Backend Components

Milestone 2 should add these backend modules:

```text
backend/app/api/chat.py
backend/app/schemas/chat.py

backend/app/agents/orchestrator.py
backend/app/agents/planner.py
backend/app/agents/tool_registry.py
backend/app/agents/trace.py
backend/app/agents/memory.py
backend/app/agents/answer_writer.py
backend/app/agents/citation_verifier.py

backend/app/providers/azure_openai.py
backend/app/tools/filing_tools.py
```

| Component | Responsibility |
| --- | --- |
| `chat.py` | Thin FastAPI route for `POST /chat`. |
| `schemas/chat.py` | Request and response models for chat, citations, trace, memory, and limitations. |
| `orchestrator.py` | Owns the agent loop and coordinates planning, tool execution, writing, verification, memory, and trace. |
| `planner.py` | Defines provider-neutral planning contracts such as planner request, planner decision, and tool call. |
| `azure_openai.py` | Implements the planner interface using Azure OpenAI-compatible tool/function calling. |
| `tool_registry.py` | Registers tools, exposes tool schemas, validates tool names and arguments, and dispatches calls. |
| `filing_tools.py` | Implements filing-analysis tools on top of existing services and repositories. |
| `memory.py` | Loads and saves chat turns and structured research context. |
| `trace.py` | Records planner decisions, tool inputs, tool outputs, errors, statuses, and timings. |
| `answer_writer.py` | Composes final assistant responses from tool results. |
| `citation_verifier.py` | Checks whether final answer claims have citation support. |

## Planner Contract

The planner interface should hide provider-specific message and tool-call payloads from the orchestrator.

Conceptual contract:

```python
class Planner:
    def plan_next_step(self, request: PlannerRequest) -> PlannerDecision:
        ...
```

Planner decisions should support:

- `tool_call`: run a registered tool.
- `final_answer`: planner believes enough information exists.
- `clarification`: planner needs more user input.
- `unsupported`: planner cannot proceed within registered tools.

The Azure OpenAI-compatible implementation may use model-native tool/function calling. Current OpenAI Python SDK documentation supports tool definitions, parsed function arguments with Pydantic models, and returning tool outputs back to the model as tool-call results. The internal contract should keep those provider details inside `backend/app/providers/azure_openai.py`.

## Tool Registry

The registry is the trust boundary between model output and backend execution.

Required behavior:

- Register a fixed list of tool names.
- Store each tool's input schema.
- Reject unknown tool names.
- Reject invalid tool arguments.
- Record validation failures in the technical trace.
- Return typed tool outputs for answer writing and verification.

First focused tool set:

| Tool | Purpose |
| --- | --- |
| `search_filing` | Retrieve relevant chunks for a ticker, filing, year, section, or topic. |
| `answer_with_citations` | Produce a cited answer from retrieved filing chunks. |
| `compare_risk_factors` | Compare risk-factor language across two filings. |
| `summarize_section` | Summarize a filing section with citations. |
| `explain_citation` | Explain why a cited chunk supports an answer. |

## Conversation Memory

Milestone 2 should persist both chat messages and structured research context.

New data concepts:

```text
Conversation
  id
  created_at
  updated_at
  title
  status

ChatMessage
  id
  conversation_id
  role
  content
  metadata_json
  created_at

ResearchMemory
  conversation_id
  ticker
  company_name
  selected_filing_ids
  selected_years
  selected_sections
  last_tool_name
  last_retrieved_chunk_ids
  unresolved_question
  updated_at

AgentTrace
  id
  conversation_id
  message_id
  step_index
  step_type
  name
  input_json
  output_json
  status
  duration_ms
  created_at
```

Memory should support follow-up questions such as:

```text
Now summarize only the AI-related changes.
```

The agent should reuse the prior ticker, filing years, selected filings, and retrieved chunk IDs when the follow-up omits them.

Vector memory is not part of Milestone 2. Structured memory is sufficient for the first agentic chatbot flow and is easier to inspect, test, and explain.

## API Contract

Milestone 2 should add `POST /chat`.

Request:

```json
{
  "conversation_id": null,
  "message": "Compare Apple's AI risk language between 2022 and 2023."
}
```

Response:

```json
{
  "conversation_id": "conversation-id",
  "assistant_message": "answer text",
  "citations": [
    {
      "chunk_id": 1,
      "section_name": "Risk Factors",
      "source_url": "sample-data/filings/AAPL-2023-10K-risk-factors.txt"
    }
  ],
  "verification": {
    "status": "supported",
    "warnings": []
  },
  "technical_trace": [
    {
      "step_index": 1,
      "step_type": "planner",
      "name": "AzureOpenAIPlanner",
      "status": "completed"
    },
    {
      "step_index": 2,
      "step_type": "tool",
      "name": "compare_risk_factors",
      "status": "completed"
    }
  ],
  "memory": {
    "ticker": "AAPL",
    "selected_years": [2022, 2023],
    "last_tool_name": "compare_risk_factors"
  },
  "limitations": []
}
```

The implementation plan may add fields when needed, but it must preserve these required response concepts: answer, citations, verification, technical trace, memory state, and limitations.

## Frontend Experience

Replace the current two-panel Q&A and comparison workspace with a chat-first analyst workspace.

```text
Main area:
  Chat thread
  Message composer
  Assistant answer cards with citations

Side area:
  Technical trace
  Memory context
  Selected citations
```

User flow:

1. User submits a natural-language message.
2. Frontend sends `POST /chat`.
3. Assistant message renders with answer, citations, verification status, and limitations.
4. Technical trace renders planner decisions, selected tools, arguments, retrieved chunk IDs, and verifier result.
5. Memory panel renders current inferred context such as ticker, years, filings, last tool, and unresolved clarification.

Milestone 2 should use request/response behavior. Streaming can be added later.

## Verification and Guardrails

The verifier should classify the final answer rather than silently passing unsupported claims.

Recommended verification statuses:

- `supported`: cited evidence supports the answer.
- `partially_supported`: answer has citations but some claims are weak or broad.
- `unsupported`: answer has no adequate citation support.
- `needs_clarification`: the agent needs more user input.

The agent should return warnings for partial support. It should refuse or ask for clarification when no supporting evidence exists.

## Testing Strategy

Automated tests should use fake provider implementations for deterministic behavior. This does not replace live Azure OpenAI verification. It ensures the orchestrator, registry, memory, trace, and response shaping are stable without network or credential dependencies.

Required backend tests:

- Fake planner selects a registered tool.
- Unknown tool name is rejected.
- Invalid tool arguments are rejected.
- Orchestrator records planner, tool, writer, verifier, and memory trace steps.
- Conversation messages are persisted.
- Structured memory updates after a successful request.
- Follow-up request reuses ticker and year context from memory.
- Answer with no citations is marked unsupported or refused.
- `POST /chat` returns answer, citations, verification, trace, memory, and limitations.

Optional live verification:

- Azure OpenAI-compatible planner receives a sample request and selects a valid tool or tool chain.
- Live verification runs only when credentials and deployment names are present.

Frontend checks:

- User can submit a chat message.
- Assistant response renders.
- Citations render.
- Technical trace renders.
- Memory context renders.
- Empty, loading, and error states are visible.

Manual demo acceptance:

- User asks: `Compare Apple's AI risk language between 2022 and 2023.`
- Agent chooses tools automatically.
- Response includes technical trace.
- Response cites evidence or clearly flags missing evidence.
- Follow-up works: `Now summarize only the AI-related changes.`

## Known Limitations for Milestone 2

- No streaming responses.
- No multi-company workflow.
- No vector memory.
- No long-term conversation summarization.
- No production authentication.
- No broad SEC ingestion workflow.
- Azure OpenAI live testing depends on local credentials and a deployed model.

## Documentation Updates Required During Implementation

Implementation must update:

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

## Definition of Done

Milestone 2 is done when:

- `POST /chat` is implemented.
- The agent uses an internal planner abstraction.
- Azure OpenAI-compatible planner is available as the default provider implementation.
- Fake planner supports deterministic automated tests.
- Focused filing tools are registered and schema-validated.
- Chat messages and structured research memory persist.
- Technical trace is returned to the frontend.
- Answer writer and citation verifier are separate from the planner.
- Frontend is chat-first and renders answer, citations, trace, memory, and limitations.
- Backend tests pass.
- Frontend build passes.
- SDLC docs are updated.

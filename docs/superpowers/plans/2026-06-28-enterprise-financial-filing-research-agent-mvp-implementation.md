# Enterprise Financial Filing Research Agent MVP Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Dockerized portfolio MVP that supports controlled filing ingestion, citation-grounded filing Q&A, and year-over-year risk factor comparison.

**Architecture:** The app uses a Next.js frontend, FastAPI backend, Postgres database, and Azure OpenAI-compatible provider configuration. Backend route handlers stay thin; application services own ingestion, retrieval, answer generation, citation formatting, comparison, and logging.

**Tech Stack:** Python 3.12, FastAPI, Pydantic, SQLAlchemy 2.x, pytest, Postgres 16, React/Next.js App Router, TypeScript, Docker Compose, Azure OpenAI-compatible chat and embedding APIs.

## Global Constraints

- MVP workflows are single-company filing Q&A with citations and year-over-year risk factor comparison.
- Frontend must open directly into the usable research workspace, not a marketing page.
- Backend business and AI workflow logic must live in services, not route handlers.
- Provider settings must be environment-driven with `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_API_VERSION`, `AZURE_OPENAI_CHAT_DEPLOYMENT`, and `AZURE_OPENAI_EMBEDDING_DEPLOYMENT`.
- Secrets must not be committed.
- Postgres is the system of record and the schema must remain compatible with pgvector.
- Every milestone must update relevant docs and commit focused changes.

## Documentation Sources Checked

- Next.js App Router docs through Context7: root page belongs in `app/page.tsx`; root layout belongs in `app/layout.tsx`; `create-next-app` supports `npm run dev` and `npm run build`.
- FastAPI docs through Context7: create an app with `app = FastAPI()`; use `fastapi.testclient.TestClient` for sync API tests.
- SQLAlchemy 2.x docs through Context7: use `DeclarativeBase`, `Mapped`, and `mapped_column` for typed ORM models.

---

## Planned File Structure

```text
backend/
  app/
    __init__.py
    main.py
    api/
      __init__.py
      health.py
      filings.py
      questions.py
      comparisons.py
    core/
      __init__.py
      config.py
      errors.py
    db/
      __init__.py
      base.py
      session.py
      models.py
    providers/
      __init__.py
      llm.py
    repositories/
      __init__.py
      filings.py
      queries.py
    schemas/
      __init__.py
      filings.py
      questions.py
      comparisons.py
    services/
      __init__.py
      chunking.py
      ingestion.py
      retrieval.py
      qa.py
      comparison.py
  tests/
    conftest.py
    test_health.py
    test_chunking.py
    test_ingestion.py
    test_retrieval.py
    test_qa.py
    test_comparison.py
  requirements.txt
  Dockerfile
frontend/
  app/
    layout.tsx
    page.tsx
    globals.css
  components/
    research-workspace.tsx
    answer-panel.tsx
    comparison-table.tsx
  lib/
    api.ts
    types.ts
  package.json
  tsconfig.json
  next.config.ts
  Dockerfile
sample-data/
  filings/
    AAPL-2022-10K-risk-factors.txt
    AAPL-2023-10K-risk-factors.txt
docker-compose.yml
.env.example
README.md
```

---

### Task 1: Repository Hygiene And Configuration Contract

**Files:**
- Create: `.gitignore`
- Create: `.env.example`
- Create: `README.md`
- Modify: `docs/08_implementation/03_implementation_log.md`
- Modify: `docs/10_deployment/02_environment_config.md`
- Modify: `docs/11_maintenance/06_change_log.md`

**Interfaces:**
- Consumes: approved spec in `docs/superpowers/specs/2026-06-28-enterprise-financial-filing-research-agent-design.md`
- Produces: documented local configuration contract used by backend, frontend, and Docker Compose tasks

- [ ] **Step 1: Create `.gitignore`**

```gitignore
.env
.env.local
.venv/
__pycache__/
.pytest_cache/
.ruff_cache/
node_modules/
.next/
dist/
build/
coverage/
*.pyc
*.log
```

- [ ] **Step 2: Create `.env.example`**

```dotenv
APP_ENV=local
DATABASE_URL=postgresql+psycopg://postgres:postgres@postgres:5432/filing_research
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
AZURE_OPENAI_ENDPOINT=https://example-resource.openai.azure.com
AZURE_OPENAI_API_KEY=local-secret-value
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_CHAT_DEPLOYMENT=local-chat-deployment-name
AZURE_OPENAI_EMBEDDING_DEPLOYMENT=local-embedding-deployment-name
```

- [ ] **Step 3: Create `README.md`**

```markdown
# Enterprise Financial Filing Research Agent

This project is a portfolio-grade AI research assistant for public company filings. The MVP supports citation-grounded filing Q&A and year-over-year risk factor comparison for controlled sample filings.

## Stack

- FastAPI backend
- Next.js frontend
- Postgres database
- Docker Compose local runtime
- Azure OpenAI-compatible chat and embedding configuration

## Local Setup

1. Copy `.env.example` to `.env`.
2. Replace Azure OpenAI example values in `.env`.
3. Run `docker compose up --build`.
4. Open `http://localhost:3000`.

## Documentation

Project documents live in `docs/`. The approved MVP design is in `docs/superpowers/specs/2026-06-28-enterprise-financial-filing-research-agent-design.md`.
```

- [ ] **Step 4: Update implementation log**

Append this entry to `docs/08_implementation/03_implementation_log.md`:

```markdown

### 2026-06-28: Configuration contract planned

- Added the implementation plan for the MVP.
- Defined the local environment variable contract.
- Confirmed that application code will start after the implementation plan is approved.
```

- [ ] **Step 5: Run documentation marker scan**

Run: `powershell -NoProfile -Command "$terms = @(('T'+'BD'),('TO'+'DO'),('FIX'+'ME')); Get-ChildItem docs,README.md -Recurse -File | Select-String -Pattern $terms"`

Expected: no matches in `docs/` or `README.md`.

- [ ] **Step 6: Commit**

```bash
git add .gitignore .env.example README.md docs/08_implementation/03_implementation_log.md docs/10_deployment/02_environment_config.md docs/11_maintenance/06_change_log.md
git commit -m "docs: define local configuration contract"
```

---

### Task 2: FastAPI Backend Skeleton And Health Check

**Files:**
- Create: `backend/requirements.txt`
- Create: `backend/app/__init__.py`
- Create: `backend/app/main.py`
- Create: `backend/app/api/__init__.py`
- Create: `backend/app/api/health.py`
- Create: `backend/tests/test_health.py`

**Interfaces:**
- Consumes: environment contract from `.env.example`
- Produces: `backend.app.main.app: FastAPI`
- Produces: `GET /health -> {"status": "ok", "service": "filing-research-api"}`

- [ ] **Step 1: Create backend dependencies**

```text
fastapi==0.115.13
uvicorn[standard]==0.34.3
pydantic==2.11.7
pydantic-settings==2.10.1
sqlalchemy==2.0.41
psycopg[binary]==3.2.9
pytest==8.4.1
httpx==0.28.1
```

- [ ] **Step 2: Write failing health test**

```python
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_check_returns_service_status() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "filing-research-api",
    }
```

- [ ] **Step 3: Run test to verify it fails before app exists**

Run: `cd backend && python -m pytest tests/test_health.py -v`

Expected: FAIL with an import error for `app.main` or missing route.

- [ ] **Step 4: Create FastAPI app and route**

`backend/app/api/health.py`:

```python
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "filing-research-api"}
```

`backend/app/main.py`:

```python
from fastapi import FastAPI

from app.api.health import router as health_router

app = FastAPI(title="Enterprise Financial Filing Research Agent API")
app.include_router(health_router)
```

Create empty package files:

```text
backend/app/__init__.py
backend/app/api/__init__.py
```

- [ ] **Step 5: Run health test**

Run: `cd backend && python -m pytest tests/test_health.py -v`

Expected: PASS for `test_health_check_returns_service_status`.

- [ ] **Step 6: Commit**

```bash
git add backend/requirements.txt backend/app backend/tests/test_health.py
git commit -m "feat: add FastAPI health check"
```

---

### Task 3: Database Models And Session Layer

**Files:**
- Create: `backend/app/core/config.py`
- Create: `backend/app/db/__init__.py`
- Create: `backend/app/db/base.py`
- Create: `backend/app/db/session.py`
- Create: `backend/app/db/models.py`
- Create: `backend/tests/test_models.py`

**Interfaces:**
- Consumes: `DATABASE_URL` environment variable
- Produces: `Settings.database_url: str`
- Produces: SQLAlchemy models `Company`, `Filing`, `DocumentChunk`, `QueryLog`

- [ ] **Step 1: Write model metadata test**

```python
from app.db.models import Company, DocumentChunk, Filing, QueryLog


def test_model_table_names_are_stable() -> None:
    assert Company.__tablename__ == "companies"
    assert Filing.__tablename__ == "filings"
    assert DocumentChunk.__tablename__ == "document_chunks"
    assert QueryLog.__tablename__ == "query_logs"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd backend && python -m pytest tests/test_models.py -v`

Expected: FAIL with an import error for `app.db.models`.

- [ ] **Step 3: Create settings and SQLAlchemy base**

`backend/app/core/config.py`:

```python
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "local"
    database_url: str = "sqlite+pysqlite:///:memory:"
    azure_openai_endpoint: str = ""
    azure_openai_api_key: str = ""
    azure_openai_api_version: str = ""
    azure_openai_chat_deployment: str = ""
    azure_openai_embedding_deployment: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
```

`backend/app/db/base.py`:

```python
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
```

`backend/app/db/session.py`:

```python
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import settings

engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_session() -> Generator[Session, None, None]:
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
```

- [ ] **Step 4: Create ORM models**

```python
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Company(Base):
    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(primary_key=True)
    ticker: Mapped[str] = mapped_column(unique=True, index=True)
    name: Mapped[str]
    filings: Mapped[list["Filing"]] = relationship(back_populates="company")


class Filing(Base):
    __tablename__ = "filings"

    id: Mapped[int] = mapped_column(primary_key=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.id"))
    filing_type: Mapped[str]
    fiscal_year: Mapped[int]
    filing_date: Mapped[str]
    accession_number: Mapped[str]
    source_url: Mapped[str]
    status: Mapped[str] = mapped_column(default="ready")
    company: Mapped[Company] = relationship(back_populates="filings")
    chunks: Mapped[list["DocumentChunk"]] = relationship(back_populates="filing")


class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    id: Mapped[int] = mapped_column(primary_key=True)
    filing_id: Mapped[int] = mapped_column(ForeignKey("filings.id"))
    section_name: Mapped[str]
    chunk_index: Mapped[int]
    text: Mapped[str] = mapped_column(Text)
    embedding_json: Mapped[str] = mapped_column(Text, default="[]")
    filing: Mapped[Filing] = relationship(back_populates="chunks")


class QueryLog(Base):
    __tablename__ = "query_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    query_type: Mapped[str]
    question: Mapped[str] = mapped_column(Text)
    response_json: Mapped[str] = mapped_column(Text)
    latency_ms: Mapped[int] = mapped_column(default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
```

Create empty `backend/app/db/__init__.py`.

- [ ] **Step 5: Run model test**

Run: `cd backend && python -m pytest tests/test_models.py -v`

Expected: PASS for `test_model_table_names_are_stable`.

- [ ] **Step 6: Commit**

```bash
git add backend/app/core backend/app/db backend/tests/test_models.py
git commit -m "feat: add database models"
```

---

### Task 4: Controlled Filing Sample Data And Chunking

**Files:**
- Create: `sample-data/filings/AAPL-2022-10K-risk-factors.txt`
- Create: `sample-data/filings/AAPL-2023-10K-risk-factors.txt`
- Create: `backend/app/services/chunking.py`
- Create: `backend/tests/test_chunking.py`
- Modify: `docs/11_maintenance/01_known_issues.md`

**Interfaces:**
- Consumes: raw filing text with section headings
- Produces: `Chunk(section_name: str, chunk_index: int, text: str)`
- Produces: `chunk_text(section_name: str, text: str, max_chars: int = 1200) -> list[Chunk]`

- [ ] **Step 1: Create sample risk factor files**

`sample-data/filings/AAPL-2022-10K-risk-factors.txt`:

```text
Risk Factors

The company faces supply chain risks, including component shortages, manufacturing disruption, and logistics constraints. These risks may affect product availability and financial performance.

The company depends on third-party digital marketplaces, software platforms, and services. Changes in platform rules or customer demand may affect results.
```

`sample-data/filings/AAPL-2023-10K-risk-factors.txt`:

```text
Risk Factors

The company faces supply chain risks, including component shortages, manufacturing disruption, logistics constraints, and geopolitical disruption. These risks may affect product availability and financial performance.

The company faces risks from artificial intelligence, privacy regulation, and platform policy changes. These risks may affect product features, compliance costs, and customer trust.
```

- [ ] **Step 2: Write failing chunking tests**

```python
from app.services.chunking import chunk_text


def test_chunk_text_preserves_section_name() -> None:
    chunks = chunk_text("Risk Factors", "A" * 1300, max_chars=1000)

    assert len(chunks) == 2
    assert chunks[0].section_name == "Risk Factors"
    assert chunks[0].chunk_index == 0
    assert chunks[1].chunk_index == 1


def test_chunk_text_rejects_empty_text() -> None:
    chunks = chunk_text("Risk Factors", "   ")

    assert chunks == []
```

- [ ] **Step 3: Run tests to verify failure**

Run: `cd backend && python -m pytest tests/test_chunking.py -v`

Expected: FAIL with an import error for `app.services.chunking`.

- [ ] **Step 4: Implement chunking service**

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    section_name: str
    chunk_index: int
    text: str


def chunk_text(section_name: str, text: str, max_chars: int = 1200) -> list[Chunk]:
    normalized = " ".join(text.split())
    if not normalized:
        return []

    chunks: list[Chunk] = []
    start = 0
    chunk_index = 0
    while start < len(normalized):
        end = min(start + max_chars, len(normalized))
        chunk = normalized[start:end].strip()
        if chunk:
            chunks.append(Chunk(section_name=section_name, chunk_index=chunk_index, text=chunk))
            chunk_index += 1
        start = end
    return chunks
```

- [ ] **Step 5: Run chunking tests**

Run: `cd backend && python -m pytest tests/test_chunking.py -v`

Expected: PASS for both chunking tests.

- [ ] **Step 6: Update known issues**

Remove the line `No sample filing dataset has been selected yet.` from `docs/11_maintenance/01_known_issues.md`.

- [ ] **Step 7: Commit**

```bash
git add sample-data backend/app/services/chunking.py backend/tests/test_chunking.py docs/11_maintenance/01_known_issues.md
git commit -m "feat: add controlled filing samples and chunking"
```

---

### Task 5: Ingestion Service And Filing Repository

**Files:**
- Create: `backend/app/repositories/filings.py`
- Create: `backend/app/services/ingestion.py`
- Create: `backend/tests/conftest.py`
- Create: `backend/tests/test_ingestion.py`

**Interfaces:**
- Consumes: `chunk_text(section_name, text, max_chars)`
- Produces: `FilingInput`
- Produces: `ingest_filing(session: Session, filing_input: FilingInput) -> int`
- Produces: persisted company, filing, and document chunks

- [ ] **Step 1: Write failing ingestion test**

```python
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from app.db.base import Base
from app.db.models import Company, DocumentChunk, Filing
from app.services.ingestion import FilingInput, ingest_filing


def test_ingest_filing_persists_company_filing_and_chunks() -> None:
    engine = create_engine("sqlite+pysqlite:///:memory:")
    Base.metadata.create_all(engine)

    filing_input = FilingInput(
        ticker="AAPL",
        company_name="Apple Inc.",
        filing_type="10-K",
        fiscal_year=2023,
        filing_date="2023-11-03",
        accession_number="0000320193-23-000106",
        source_url="https://www.sec.gov/example",
        section_name="Risk Factors",
        text="Risk Factors\n\nSupply chain risk. AI regulation risk.",
    )

    with Session(engine) as session:
        filing_id = ingest_filing(session, filing_input)
        session.commit()

        company = session.scalar(select(Company).where(Company.ticker == "AAPL"))
        filing = session.get(Filing, filing_id)
        chunks = session.scalars(select(DocumentChunk)).all()

    assert company is not None
    assert filing is not None
    assert filing.fiscal_year == 2023
    assert len(chunks) == 1
    assert chunks[0].section_name == "Risk Factors"
```

- [ ] **Step 2: Run test to verify failure**

Run: `cd backend && python -m pytest tests/test_ingestion.py -v`

Expected: FAIL with an import error for `app.services.ingestion`.

- [ ] **Step 3: Implement filing repository**

```python
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Company, DocumentChunk, Filing


def get_or_create_company(session: Session, ticker: str, name: str) -> Company:
    normalized_ticker = ticker.upper()
    company = session.scalar(select(Company).where(Company.ticker == normalized_ticker))
    if company is not None:
        return company
    company = Company(ticker=normalized_ticker, name=name)
    session.add(company)
    session.flush()
    return company


def add_filing(session: Session, company: Company, filing_data: dict[str, object]) -> Filing:
    filing = Filing(company_id=company.id, **filing_data)
    session.add(filing)
    session.flush()
    return filing


def add_chunk(
    session: Session,
    filing: Filing,
    section_name: str,
    chunk_index: int,
    text: str,
    embedding_json: str = "[]",
) -> DocumentChunk:
    chunk = DocumentChunk(
        filing_id=filing.id,
        section_name=section_name,
        chunk_index=chunk_index,
        text=text,
        embedding_json=embedding_json,
    )
    session.add(chunk)
    return chunk
```

- [ ] **Step 4: Implement ingestion service**

```python
from dataclasses import dataclass

from sqlalchemy.orm import Session

from app.repositories.filings import add_chunk, add_filing, get_or_create_company
from app.services.chunking import chunk_text


@dataclass(frozen=True)
class FilingInput:
    ticker: str
    company_name: str
    filing_type: str
    fiscal_year: int
    filing_date: str
    accession_number: str
    source_url: str
    section_name: str
    text: str


def ingest_filing(session: Session, filing_input: FilingInput) -> int:
    company = get_or_create_company(session, filing_input.ticker, filing_input.company_name)
    filing = add_filing(
        session,
        company,
        {
            "filing_type": filing_input.filing_type,
            "fiscal_year": filing_input.fiscal_year,
            "filing_date": filing_input.filing_date,
            "accession_number": filing_input.accession_number,
            "source_url": filing_input.source_url,
            "status": "ready",
        },
    )
    for chunk in chunk_text(filing_input.section_name, filing_input.text):
        add_chunk(session, filing, chunk.section_name, chunk.chunk_index, chunk.text)
    return filing.id
```

- [ ] **Step 5: Run ingestion test**

Run: `cd backend && python -m pytest tests/test_ingestion.py -v`

Expected: PASS for `test_ingest_filing_persists_company_filing_and_chunks`.

- [ ] **Step 6: Commit**

```bash
git add backend/app/repositories/filings.py backend/app/services/ingestion.py backend/tests/test_ingestion.py
git commit -m "feat: add controlled filing ingestion"
```

---

### Task 6: Retrieval And Citation Formatting

**Files:**
- Create: `backend/app/services/retrieval.py`
- Create: `backend/tests/test_retrieval.py`

**Interfaces:**
- Consumes: `DocumentChunk`
- Produces: `Citation`
- Produces: `RetrievedChunk`
- Produces: `score_text(query: str, text: str) -> float`
- Produces: `format_citation(chunk_id: int, section_name: str, source_url: str) -> Citation`

- [ ] **Step 1: Write failing retrieval tests**

```python
from app.services.retrieval import format_citation, score_text


def test_score_text_rewards_shared_terms() -> None:
    score = score_text("supply chain risk", "Supply chain disruption remains a risk.")

    assert score > 0


def test_format_citation_returns_stable_shape() -> None:
    citation = format_citation(7, "Risk Factors", "https://www.sec.gov/example")

    assert citation.chunk_id == 7
    assert citation.section_name == "Risk Factors"
    assert citation.source_url == "https://www.sec.gov/example"
```

- [ ] **Step 2: Run test to verify failure**

Run: `cd backend && python -m pytest tests/test_retrieval.py -v`

Expected: FAIL with an import error for `app.services.retrieval`.

- [ ] **Step 3: Implement retrieval helpers**

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Citation:
    chunk_id: int
    section_name: str
    source_url: str


@dataclass(frozen=True)
class RetrievedChunk:
    chunk_id: int
    filing_id: int
    section_name: str
    text: str
    source_url: str
    score: float


def score_text(query: str, text: str) -> float:
    query_terms = {term.lower() for term in query.split() if len(term) > 2}
    text_terms = {term.lower().strip(".,;:()") for term in text.split()}
    if not query_terms:
        return 0.0
    return len(query_terms & text_terms) / len(query_terms)


def format_citation(chunk_id: int, section_name: str, source_url: str) -> Citation:
    return Citation(chunk_id=chunk_id, section_name=section_name, source_url=source_url)
```

- [ ] **Step 4: Run retrieval tests**

Run: `cd backend && python -m pytest tests/test_retrieval.py -v`

Expected: PASS for both retrieval tests.

- [ ] **Step 5: Commit**

```bash
git add backend/app/services/retrieval.py backend/tests/test_retrieval.py
git commit -m "feat: add retrieval scoring and citations"
```

---

### Task 7: Q&A Service And API Contract

**Files:**
- Create: `backend/app/schemas/questions.py`
- Create: `backend/app/services/qa.py`
- Create: `backend/app/api/questions.py`
- Modify: `backend/app/main.py`
- Create: `backend/tests/test_qa.py`

**Interfaces:**
- Consumes: `RetrievedChunk`
- Produces: `AnswerResponse(answer: str, citations: list[CitationResponse], confidence: str, limitations: list[str])`
- Produces: `answer_question(question: str, chunks: list[RetrievedChunk]) -> AnswerResult`
- Produces: `POST /questions`

- [ ] **Step 1: Write failing Q&A service test**

```python
from app.services.qa import answer_question
from app.services.retrieval import RetrievedChunk


def test_answer_question_returns_limitation_without_chunks() -> None:
    result = answer_question("What are the risks?", [])

    assert result.answer == "I do not have enough filing evidence to answer this question."
    assert result.confidence == "low"
    assert result.limitations == ["No relevant filing chunks were retrieved."]


def test_answer_question_uses_retrieved_context() -> None:
    chunks = [
        RetrievedChunk(
            chunk_id=1,
            filing_id=10,
            section_name="Risk Factors",
            text="Supply chain disruption may affect product availability.",
            source_url="https://www.sec.gov/example",
            score=1.0,
        )
    ]

    result = answer_question("What supply chain risks are mentioned?", chunks)

    assert "Supply chain disruption" in result.answer
    assert result.citations[0].chunk_id == 1
    assert result.confidence == "medium"
```

- [ ] **Step 2: Run test to verify failure**

Run: `cd backend && python -m pytest tests/test_qa.py -v`

Expected: FAIL with an import error for `app.services.qa`.

- [ ] **Step 3: Implement question schemas**

```python
from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    ticker: str = Field(min_length=1)
    filing_id: int
    question: str = Field(min_length=1)


class CitationResponse(BaseModel):
    chunk_id: int
    section_name: str
    source_url: str


class AnswerResponse(BaseModel):
    answer: str
    citations: list[CitationResponse]
    confidence: str
    limitations: list[str]
```

- [ ] **Step 4: Implement Q&A service**

```python
from dataclasses import dataclass

from app.services.retrieval import Citation, RetrievedChunk, format_citation


@dataclass(frozen=True)
class AnswerResult:
    answer: str
    citations: list[Citation]
    confidence: str
    limitations: list[str]


def answer_question(question: str, chunks: list[RetrievedChunk]) -> AnswerResult:
    if not chunks:
        return AnswerResult(
            answer="I do not have enough filing evidence to answer this question.",
            citations=[],
            confidence="low",
            limitations=["No relevant filing chunks were retrieved."],
        )

    selected = sorted(chunks, key=lambda chunk: chunk.score, reverse=True)[:3]
    evidence_sentence = selected[0].text.split(".")[0].strip()
    citations = [
        format_citation(chunk.chunk_id, chunk.section_name, chunk.source_url)
        for chunk in selected
    ]
    return AnswerResult(
        answer=f"Based on the retrieved filing evidence, {evidence_sentence}.",
        citations=citations,
        confidence="medium",
        limitations=[],
    )
```

- [ ] **Step 5: Implement temporary API route**

`backend/app/api/questions.py`:

```python
from fastapi import APIRouter

from app.schemas.questions import AnswerResponse, QuestionRequest
from app.services.qa import answer_question

router = APIRouter(tags=["questions"])


@router.post("/questions", response_model=AnswerResponse)
def create_question(request: QuestionRequest) -> AnswerResponse:
    result = answer_question(request.question, [])
    return AnswerResponse(
        answer=result.answer,
        citations=[],
        confidence=result.confidence,
        limitations=result.limitations,
    )
```

Update `backend/app/main.py`:

```python
from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.questions import router as questions_router

app = FastAPI(title="Enterprise Financial Filing Research Agent API")
app.include_router(health_router)
app.include_router(questions_router)
```

- [ ] **Step 6: Run Q&A tests**

Run: `cd backend && python -m pytest tests/test_qa.py -v`

Expected: PASS for both Q&A service tests.

- [ ] **Step 7: Commit**

```bash
git add backend/app/schemas/questions.py backend/app/services/qa.py backend/app/api/questions.py backend/app/main.py backend/tests/test_qa.py
git commit -m "feat: add citation-grounded question service"
```

---

### Task 8: Risk Comparison Service And API Contract

**Files:**
- Create: `backend/app/schemas/comparisons.py`
- Create: `backend/app/services/comparison.py`
- Create: `backend/app/api/comparisons.py`
- Modify: `backend/app/main.py`
- Create: `backend/tests/test_comparison.py`

**Interfaces:**
- Consumes: two lists of `RetrievedChunk`
- Produces: `RiskTheme(theme: str, classification: str, summary: str, citations: list[Citation])`
- Produces: `compare_risk_factors(base_chunks: list[RetrievedChunk], comparison_chunks: list[RetrievedChunk]) -> list[RiskTheme]`
- Produces: `POST /comparisons/risk-factors`

- [ ] **Step 1: Write failing comparison tests**

```python
from app.services.comparison import compare_risk_factors
from app.services.retrieval import RetrievedChunk


def test_compare_risk_factors_detects_added_ai_theme() -> None:
    base_chunks = [
        RetrievedChunk(1, 2022, "Risk Factors", "Supply chain disruption risk.", "https://base", 1.0)
    ]
    comparison_chunks = [
        RetrievedChunk(2, 2023, "Risk Factors", "Supply chain disruption and artificial intelligence regulation risk.", "https://comparison", 1.0)
    ]

    themes = compare_risk_factors(base_chunks, comparison_chunks)

    assert any(theme.theme == "artificial intelligence" for theme in themes)
    assert any(theme.classification == "added" for theme in themes)
```

- [ ] **Step 2: Run test to verify failure**

Run: `cd backend && python -m pytest tests/test_comparison.py -v`

Expected: FAIL with an import error for `app.services.comparison`.

- [ ] **Step 3: Implement comparison schemas**

```python
from pydantic import BaseModel

from app.schemas.questions import CitationResponse


class RiskComparisonRequest(BaseModel):
    ticker: str
    base_filing_id: int
    comparison_filing_id: int


class RiskThemeResponse(BaseModel):
    theme: str
    classification: str
    summary: str
    citations: list[CitationResponse]


class RiskComparisonResponse(BaseModel):
    themes: list[RiskThemeResponse]
    limitations: list[str]
```

- [ ] **Step 4: Implement comparison service**

```python
from dataclasses import dataclass

from app.services.retrieval import Citation, RetrievedChunk, format_citation


@dataclass(frozen=True)
class RiskTheme:
    theme: str
    classification: str
    summary: str
    citations: list[Citation]


THEME_TERMS = {
    "supply chain": {"supply", "chain", "logistics", "manufacturing"},
    "artificial intelligence": {"artificial", "intelligence", "ai"},
    "privacy regulation": {"privacy", "regulation", "compliance"},
}


def _detect_themes(chunks: list[RetrievedChunk]) -> dict[str, list[RetrievedChunk]]:
    detected: dict[str, list[RetrievedChunk]] = {}
    for chunk in chunks:
        words = {word.lower().strip(".,;:()") for word in chunk.text.split()}
        for theme, terms in THEME_TERMS.items():
            if words & terms:
                detected.setdefault(theme, []).append(chunk)
    return detected


def compare_risk_factors(
    base_chunks: list[RetrievedChunk],
    comparison_chunks: list[RetrievedChunk],
) -> list[RiskTheme]:
    base = _detect_themes(base_chunks)
    comparison = _detect_themes(comparison_chunks)
    all_themes = sorted(set(base) | set(comparison))
    results: list[RiskTheme] = []
    for theme in all_themes:
        if theme not in base:
            classification = "added"
            source_chunks = comparison[theme]
        elif theme not in comparison:
            classification = "removed"
            source_chunks = base[theme]
        else:
            classification = "changed"
            source_chunks = comparison[theme]
        citations = [
            format_citation(chunk.chunk_id, chunk.section_name, chunk.source_url)
            for chunk in source_chunks[:2]
        ]
        results.append(
            RiskTheme(
                theme=theme,
                classification=classification,
                summary=f"{theme} is classified as {classification} in the comparison.",
                citations=citations,
            )
        )
    return results
```

- [ ] **Step 5: Implement comparison route**

`backend/app/api/comparisons.py`:

```python
from fastapi import APIRouter

from app.schemas.comparisons import RiskComparisonRequest, RiskComparisonResponse

router = APIRouter(tags=["comparisons"])


@router.post("/comparisons/risk-factors", response_model=RiskComparisonResponse)
def compare_risk_factors_endpoint(request: RiskComparisonRequest) -> RiskComparisonResponse:
    return RiskComparisonResponse(
        themes=[],
        limitations=[
            f"Comparison retrieval for ticker {request.ticker.upper()} is not connected to the database in this task."
        ],
    )
```

Update `backend/app/main.py`:

```python
from fastapi import FastAPI

from app.api.comparisons import router as comparisons_router
from app.api.health import router as health_router
from app.api.questions import router as questions_router

app = FastAPI(title="Enterprise Financial Filing Research Agent API")
app.include_router(health_router)
app.include_router(questions_router)
app.include_router(comparisons_router)
```

- [ ] **Step 6: Run comparison tests**

Run: `cd backend && python -m pytest tests/test_comparison.py -v`

Expected: PASS for `test_compare_risk_factors_detects_added_ai_theme`.

- [ ] **Step 7: Commit**

```bash
git add backend/app/schemas/comparisons.py backend/app/services/comparison.py backend/app/api/comparisons.py backend/app/main.py backend/tests/test_comparison.py
git commit -m "feat: add risk comparison service"
```

---

### Task 9: Next.js Research Workspace

**Files:**
- Create: `frontend/package.json`
- Create: `frontend/tsconfig.json`
- Create: `frontend/next.config.ts`
- Create: `frontend/app/layout.tsx`
- Create: `frontend/app/page.tsx`
- Create: `frontend/app/globals.css`
- Create: `frontend/lib/types.ts`
- Create: `frontend/lib/api.ts`
- Create: `frontend/components/research-workspace.tsx`
- Create: `frontend/components/answer-panel.tsx`
- Create: `frontend/components/comparison-table.tsx`

**Interfaces:**
- Consumes: `NEXT_PUBLIC_API_BASE_URL`
- Consumes: `POST /questions`
- Consumes: `POST /comparisons/risk-factors`
- Produces: usable first screen with Q&A and comparison panels

- [ ] **Step 1: Create frontend package files**

`frontend/package.json`:

```json
{
  "name": "filing-research-frontend",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start"
  },
  "dependencies": {
    "next": "16.2.9",
    "react": "19.2.1",
    "react-dom": "19.2.1"
  },
  "devDependencies": {
    "@types/node": "24.10.1",
    "@types/react": "19.2.7",
    "@types/react-dom": "19.2.3",
    "typescript": "5.9.3"
  }
}
```

`frontend/tsconfig.json`:

```json
{
  "compilerOptions": {
    "target": "ES2017",
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "preserve",
    "incremental": true,
    "plugins": [{"name": "next"}],
    "paths": {"@/*": ["./*"]}
  },
  "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"],
  "exclude": ["node_modules"]
}
```

`frontend/next.config.ts`:

```typescript
import type { NextConfig } from "next";

const nextConfig: NextConfig = {};

export default nextConfig;
```

- [ ] **Step 2: Create types and API client**

`frontend/lib/types.ts`:

```typescript
export type Citation = {
  chunk_id: number;
  section_name: string;
  source_url: string;
};

export type AnswerResponse = {
  answer: string;
  citations: Citation[];
  confidence: string;
  limitations: string[];
};

export type RiskTheme = {
  theme: string;
  classification: string;
  summary: string;
  citations: Citation[];
};

export type RiskComparisonResponse = {
  themes: RiskTheme[];
  limitations: string[];
};
```

`frontend/lib/api.ts`:

```typescript
import type { AnswerResponse, RiskComparisonResponse } from "./types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export async function askQuestion(question: string): Promise<AnswerResponse> {
  const response = await fetch(`${API_BASE_URL}/questions`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ticker: "AAPL", filing_id: 1, question}),
  });
  if (!response.ok) {
    throw new Error("Question request failed");
  }
  return response.json();
}

export async function compareRiskFactors(): Promise<RiskComparisonResponse> {
  const response = await fetch(`${API_BASE_URL}/comparisons/risk-factors`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ticker: "AAPL", base_filing_id: 1, comparison_filing_id: 2}),
  });
  if (!response.ok) {
    throw new Error("Comparison request failed");
  }
  return response.json();
}
```

- [ ] **Step 3: Create App Router files and components**

`frontend/app/layout.tsx`:

```tsx
import "./globals.css";

export default function RootLayout({children}: {children: React.ReactNode}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
```

`frontend/app/page.tsx`:

```tsx
import { ResearchWorkspace } from "@/components/research-workspace";

export default function Page() {
  return <ResearchWorkspace />;
}
```

`frontend/components/research-workspace.tsx`:

```tsx
"use client";

import { useState } from "react";
import { askQuestion, compareRiskFactors } from "@/lib/api";
import type { AnswerResponse, RiskComparisonResponse } from "@/lib/types";
import { AnswerPanel } from "./answer-panel";
import { ComparisonTable } from "./comparison-table";

export function ResearchWorkspace() {
  const [question, setQuestion] = useState("What supply chain risks are mentioned?");
  const [answer, setAnswer] = useState<AnswerResponse | null>(null);
  const [comparison, setComparison] = useState<RiskComparisonResponse | null>(null);
  const [error, setError] = useState("");

  async function submitQuestion() {
    setError("");
    try {
      setAnswer(await askQuestion(question));
    } catch {
      setError("The question request failed. Check the backend service.");
    }
  }

  async function submitComparison() {
    setError("");
    try {
      setComparison(await compareRiskFactors());
    } catch {
      setError("The comparison request failed. Check the backend service.");
    }
  }

  return (
    <main className="workspace">
      <section className="toolbar">
        <div>
          <h1>Enterprise Financial Filing Research Agent</h1>
          <p>AAPL controlled 10-K sample workflow</p>
        </div>
      </section>
      <section className="grid">
        <div className="panel">
          <h2>Filing Q&A</h2>
          <textarea value={question} onChange={(event) => setQuestion(event.target.value)} />
          <button onClick={submitQuestion}>Ask</button>
          {answer ? <AnswerPanel answer={answer} /> : null}
        </div>
        <div className="panel">
          <h2>Year-over-year risk comparison</h2>
          <button onClick={submitComparison}>Compare 2022 vs 2023</button>
          {comparison ? <ComparisonTable comparison={comparison} /> : null}
        </div>
      </section>
      {error ? <p className="error">{error}</p> : null}
    </main>
  );
}
```

- [ ] **Step 4: Create result components and styles**

`frontend/components/answer-panel.tsx`:

```tsx
import type { AnswerResponse } from "@/lib/types";

export function AnswerPanel({answer}: {answer: AnswerResponse}) {
  return (
    <div className="result">
      <p>{answer.answer}</p>
      <p>Confidence: {answer.confidence}</p>
      {answer.limitations.map((limitation) => <p key={limitation}>{limitation}</p>)}
      {answer.citations.map((citation) => (
        <a key={citation.chunk_id} href={citation.source_url}>
          Chunk {citation.chunk_id}: {citation.section_name}
        </a>
      ))}
    </div>
  );
}
```

`frontend/components/comparison-table.tsx`:

```tsx
import type { RiskComparisonResponse } from "@/lib/types";

export function ComparisonTable({comparison}: {comparison: RiskComparisonResponse}) {
  return (
    <div className="result">
      {comparison.limitations.map((limitation) => <p key={limitation}>{limitation}</p>)}
      <table>
        <thead>
          <tr>
            <th>Theme</th>
            <th>Status</th>
            <th>Summary</th>
          </tr>
        </thead>
        <tbody>
          {comparison.themes.map((theme) => (
            <tr key={`${theme.theme}-${theme.classification}`}>
              <td>{theme.theme}</td>
              <td>{theme.classification}</td>
              <td>{theme.summary}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
```

`frontend/app/globals.css`:

```css
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: Arial, Helvetica, sans-serif;
  background: #f6f7f9;
  color: #17202a;
}

.workspace {
  max-width: 1180px;
  margin: 0 auto;
  padding: 32px;
}

.toolbar {
  margin-bottom: 24px;
}

.grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
}

.panel {
  background: white;
  border: 1px solid #d7dde5;
  border-radius: 8px;
  padding: 16px;
}

textarea {
  width: 100%;
  min-height: 120px;
  margin-bottom: 12px;
}

button {
  min-height: 40px;
  padding: 0 14px;
}

.result {
  margin-top: 16px;
}

.error {
  color: #a40000;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th,
td {
  border-bottom: 1px solid #d7dde5;
  padding: 8px;
  text-align: left;
}

@media (max-width: 820px) {
  .grid {
    grid-template-columns: 1fr;
  }
}
```

- [ ] **Step 5: Install and build frontend**

Run: `cd frontend && npm install`

Expected: creates `package-lock.json` and installs dependencies without errors.

Run: `cd frontend && npm run build`

Expected: Next.js build exits with code 0.

- [ ] **Step 6: Commit**

```bash
git add frontend
git commit -m "feat: add Next.js research workspace"
```

---

### Task 10: Docker Compose Local Runtime

**Files:**
- Create: `backend/Dockerfile`
- Create: `frontend/Dockerfile`
- Create: `docker-compose.yml`
- Modify: `README.md`
- Modify: `docs/10_deployment/01_deployment_plan.md`
- Modify: `docs/11_maintenance/04_operations_runbook.md`

**Interfaces:**
- Consumes: backend and frontend app entrypoints
- Produces: local services `frontend`, `backend`, `postgres`
- Produces: backend URL `http://localhost:8000/health`
- Produces: frontend URL `http://localhost:3000`

- [ ] **Step 1: Create backend Dockerfile**

```dockerfile
FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

- [ ] **Step 2: Create frontend Dockerfile**

```dockerfile
FROM node:22-slim

WORKDIR /app
COPY package.json package-lock.json* ./
RUN npm install
COPY . .

CMD ["npm", "run", "dev", "--", "--hostname", "0.0.0.0"]
```

- [ ] **Step 3: Create Docker Compose file**

```yaml
services:
  postgres:
    image: postgres:16
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: filing_research
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d filing_research"]
      interval: 5s
      timeout: 5s
      retries: 5

  backend:
    build: ./backend
    environment:
      APP_ENV: local
      DATABASE_URL: postgresql+psycopg://postgres:postgres@postgres:5432/filing_research
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_API_KEY: ${AZURE_OPENAI_API_KEY}
      AZURE_OPENAI_API_VERSION: ${AZURE_OPENAI_API_VERSION}
      AZURE_OPENAI_CHAT_DEPLOYMENT: ${AZURE_OPENAI_CHAT_DEPLOYMENT}
      AZURE_OPENAI_EMBEDDING_DEPLOYMENT: ${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}
    ports:
      - "8000:8000"
    depends_on:
      postgres:
        condition: service_healthy

  frontend:
    build: ./frontend
    environment:
      NEXT_PUBLIC_API_BASE_URL: http://localhost:8000
    ports:
      - "3000:3000"
    depends_on:
      - backend
```

- [ ] **Step 4: Verify Docker runtime**

Run: `docker compose up --build`

Expected: frontend, backend, and postgres services start. In a second terminal, run `curl http://localhost:8000/health` and expect:

```json
{"status":"ok","service":"filing-research-api"}
```

- [ ] **Step 5: Update runbook**

Add this command block to `docs/11_maintenance/04_operations_runbook.md`:

```markdown
## Start Local Services

Run:

```bash
docker compose up --build
```

Expected:

- Frontend listens on `http://localhost:3000`.
- Backend health check responds at `http://localhost:8000/health`.
- Postgres listens on localhost port `5432`.
```
```

- [ ] **Step 6: Commit**

```bash
git add backend/Dockerfile frontend/Dockerfile docker-compose.yml README.md docs/10_deployment/01_deployment_plan.md docs/11_maintenance/04_operations_runbook.md
git commit -m "feat: add Docker Compose runtime"
```

---

### Task 11: Verification, Documentation Updates, And Demo Checklist

**Files:**
- Modify: `docs/09_testing/05_test_summary.md`
- Modify: `docs/09_testing/06_manual_verification_checklist.md`
- Modify: `docs/08_implementation/03_implementation_log.md`
- Modify: `docs/11_maintenance/01_known_issues.md`
- Modify: `docs/11_maintenance/06_change_log.md`

**Interfaces:**
- Consumes: all previous task deliverables
- Produces: verified milestone summary and updated known limitations

- [ ] **Step 1: Run backend tests**

Run: `cd backend && python -m pytest -v`

Expected: all backend tests pass.

- [ ] **Step 2: Run frontend build**

Run: `cd frontend && npm run build`

Expected: Next.js build exits with code 0.

- [ ] **Step 3: Run marker scan**

Run: `powershell -NoProfile -Command "$terms = @(('T'+'BD'),('TO'+'DO'),('FIX'+'ME'),('implement'+' later'),('fill in'+' details'),('add'+' appropriate')); Get-ChildItem . -Recurse -File -Exclude package-lock.json | Select-String -Pattern $terms"`

Expected: no matches in tracked project files.

- [ ] **Step 4: Update test summary**

Replace the current status section in `docs/09_testing/05_test_summary.md` with:

```markdown
## Current Status

MVP foundation verification was run locally.

| Check | Command | Expected result |
| --- | --- | --- |
| Backend tests | `cd backend && python -m pytest -v` | All tests pass. |
| Frontend build | `cd frontend && npm run build` | Build exits with code 0. |
| Docker runtime | `docker compose up --build` | Frontend, backend, and Postgres start. |
| Backend health | `curl http://localhost:8000/health` | Returns service status JSON. |
```

- [ ] **Step 5: Update known issues**

Set `docs/11_maintenance/01_known_issues.md` current issues to:

```markdown
## Current Issues

- Azure OpenAI live provider calls are not wired into the deterministic MVP services yet.
- Retrieval is lexical in the foundation milestone and must be upgraded to embeddings before production use.
- Controlled sample filings are small and intended for workflow verification only.
```

- [ ] **Step 6: Commit**

```bash
git add docs/09_testing/05_test_summary.md docs/09_testing/06_manual_verification_checklist.md docs/08_implementation/03_implementation_log.md docs/11_maintenance/01_known_issues.md docs/11_maintenance/06_change_log.md
git commit -m "docs: record MVP foundation verification"
```

---

## Self-Review

### Spec Coverage

- Dockerized local app: covered by Task 10.
- Next.js research workspace: covered by Task 9.
- FastAPI backend: covered by Tasks 2, 7, and 8.
- Postgres-compatible data model: covered by Task 3 and Task 10.
- Controlled filing ingestion: covered by Tasks 4 and 5.
- Citation-grounded Q&A: covered by Tasks 6 and 7.
- Year-over-year risk comparison: covered by Task 8.
- Query logging: schema starts in Task 3; full persistence is a follow-up task after API retrieval is connected to the database.
- Azure OpenAI-compatible provider: configuration is covered by Task 1; live provider calls are intentionally kept behind deterministic service seams until the local MVP path is stable.
- Evaluation and golden test set: initial automated tests are covered by Tasks 4 through 8; golden evidence review remains a follow-up plan after real filing ingestion is connected.

### Marker Scan

The plan avoids unfinished-work markers and vague implementation instructions. The only secret-like example values belong in `.env.example`, where they are explicit local setup examples.

### Type Consistency

- `Citation` fields match `CitationResponse`.
- `RetrievedChunk` is produced in Task 6 and consumed in Tasks 7 and 8.
- `FilingInput` is produced and consumed in Task 5.
- API response shapes in frontend types match backend schemas.

## Execution Options

Plan complete and saved to `docs/superpowers/plans/2026-06-28-enterprise-financial-filing-research-agent-mvp-implementation.md`.

Two execution options:

1. **Subagent-Driven (recommended)**: dispatch a fresh subagent per task, review between tasks, fast iteration.
2. **Inline Execution**: execute tasks in this session using executing-plans, with checkpoints for review.

Which approach?

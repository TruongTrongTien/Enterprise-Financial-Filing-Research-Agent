from __future__ import annotations

from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.agents.tool_registry import ToolRegistry
from app.db.models import DocumentChunk
from app.repositories.filings import (
    find_filing_by_ticker_year,
    list_chunks_for_filing,
    search_chunks,
)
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


def _chunk_to_retrieved(chunk: DocumentChunk, score: float = 1.0) -> RetrievedChunk:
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
        retrieved = [
            _chunk_to_retrieved(chunk, score_text(args.query, chunk.text))
            for chunk in chunks
        ]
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
        comparison_filing = find_filing_by_ticker_year(
            session, args.ticker, args.comparison_year, "10-K"
        )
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

        base_chunks = [
            _chunk_to_retrieved(chunk)
            for chunk in list_chunks_for_filing(session, base_filing.id)
        ]
        comparison_chunks = [
            _chunk_to_retrieved(chunk)
            for chunk in list_chunks_for_filing(session, comparison_filing.id)
        ]
        themes = compare_risk_factor_chunks(base_chunks, comparison_chunks)
        citation_ids = [
            citation.chunk_id for theme in themes for citation in theme.citations
        ]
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
            return {
                "summary": "",
                "citations": [],
                "limitations": ["Filing was not found."],
                "memory_updates": {},
            }
        chunks = [
            chunk
            for chunk in list_chunks_for_filing(session, filing.id)
            if chunk.section_name == args.section_name
        ]
        citations = [
            {
                "chunk_id": chunk.id,
                "section_name": chunk.section_name,
                "source_url": filing.source_url,
            }
            for chunk in chunks[:3]
        ]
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
            "explanation": (
                f"Chunk {args.chunk_id} is cited because it contains evidence related to: {args.claim}"
            ),
            "citations": [
                {"chunk_id": args.chunk_id, "section_name": "Referenced chunk", "source_url": ""}
            ],
            "limitations": [],
            "memory_updates": {"last_tool_name": "explain_citation"},
        }

    registry.register(
        "search_filing", "Retrieve relevant filing chunks.", SearchFilingArgs, search_filing
    )
    registry.register(
        "answer_with_citations",
        "Answer a question using retrieved chunks.",
        AnswerWithCitationsArgs,
        answer_with_citations,
    )
    registry.register(
        "compare_risk_factors",
        "Compare risk factors across two fiscal years.",
        CompareRiskFactorsArgs,
        compare_risk_factors,
    )
    registry.register(
        "summarize_section",
        "Summarize a filing section.",
        SummarizeSectionArgs,
        summarize_section,
    )
    registry.register(
        "explain_citation",
        "Explain why a citation supports a claim.",
        ExplainCitationArgs,
        explain_citation,
    )
    return registry

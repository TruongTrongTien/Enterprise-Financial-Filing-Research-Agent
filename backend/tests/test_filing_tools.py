from app.db.models import Company, DocumentChunk, Filing
from app.tools.filing_tools import build_filing_tool_registry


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

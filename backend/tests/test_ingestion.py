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

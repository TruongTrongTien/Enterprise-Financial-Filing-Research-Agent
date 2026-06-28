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

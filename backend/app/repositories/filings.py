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
    session.flush()
    return chunk

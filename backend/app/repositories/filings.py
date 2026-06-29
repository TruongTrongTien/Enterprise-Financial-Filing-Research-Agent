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


def list_chunks_for_filing(session: Session, filing_id: int) -> list[DocumentChunk]:
    return list(
        session.scalars(
            select(DocumentChunk)
            .where(DocumentChunk.filing_id == filing_id)
            .order_by(DocumentChunk.chunk_index)
        )
    )


def find_filing_by_ticker_year(
    session: Session,
    ticker: str,
    fiscal_year: int,
    filing_type: str | None = None,
) -> Filing | None:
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
    statement = (
        select(DocumentChunk)
        .join(Filing)
        .join(Company)
        .where(Company.ticker == ticker.upper())
    )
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

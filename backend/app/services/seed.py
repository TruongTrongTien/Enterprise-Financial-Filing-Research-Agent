from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Filing
from app.services.ingestion import FilingInput, ingest_filing

# sample-data lives at <repo_root>/sample-data
_REPO_ROOT = Path(__file__).resolve().parents[3]
_SAMPLE_DIR = _REPO_ROOT / "sample-data" / "filings"


@dataclass(frozen=True)
class SeedRecord:
    ticker: str
    company_name: str
    filing_type: str
    fiscal_year: int
    filing_date: str
    accession_number: str
    section_name: str
    file_name: str


SAMPLE_FILINGS: tuple[SeedRecord, ...] = (
    SeedRecord(
        ticker="AAPL",
        company_name="Apple Inc.",
        filing_type="10-K",
        fiscal_year=2022,
        filing_date="2022-10-28",
        accession_number="sample-AAPL-2022-10K",
        section_name="Risk Factors",
        file_name="AAPL-2022-10K-risk-factors.txt",
    ),
    SeedRecord(
        ticker="AAPL",
        company_name="Apple Inc.",
        filing_type="10-K",
        fiscal_year=2023,
        filing_date="2023-11-03",
        accession_number="sample-AAPL-2023-10K",
        section_name="Risk Factors",
        file_name="AAPL-2023-10K-risk-factors.txt",
    ),
)


@dataclass(frozen=True)
class SeedResult:
    inserted: list[str]
    skipped: list[str]


def seed_sample_filings(session: Session, sample_dir: Path = _SAMPLE_DIR) -> SeedResult:
    inserted: list[str] = []
    skipped: list[str] = []

    for record in SAMPLE_FILINGS:
        existing = session.scalar(
            select(Filing).where(Filing.accession_number == record.accession_number)
        )
        if existing is not None:
            skipped.append(record.accession_number)
            continue

        file_path = sample_dir / record.file_name
        if not file_path.exists():
            skipped.append(f"{record.accession_number} (missing file: {file_path})")
            continue

        text = file_path.read_text(encoding="utf-8")
        ingest_filing(
            session,
            FilingInput(
                ticker=record.ticker,
                company_name=record.company_name,
                filing_type=record.filing_type,
                fiscal_year=record.fiscal_year,
                filing_date=record.filing_date,
                accession_number=record.accession_number,
                source_url=f"sample-data/filings/{record.file_name}",
                section_name=record.section_name,
                text=text,
            ),
        )
        inserted.append(record.accession_number)

    return SeedResult(inserted=inserted, skipped=skipped)

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from app.db.base import Base
from app.db.models import DocumentChunk, Filing
from app.db.session import get_session
from app.main import app
from app.services.seed import seed_sample_filings


engine = create_engine("sqlite+pysqlite:///file::memory:?cache=shared&uri=true")
Base.metadata.create_all(engine)


def override_get_session():
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()


app.dependency_overrides[get_session] = override_get_session
client = TestClient(app)


def test_seed_endpoint_inserts_then_skips_on_second_call() -> None:
    first = client.post("/admin/seed/sample-filings")
    assert first.status_code == 200
    payload = first.json()
    assert sorted(payload["inserted"]) == ["sample-AAPL-2022-10K", "sample-AAPL-2023-10K"]
    assert payload["skipped"] == []

    second = client.post("/admin/seed/sample-filings")
    assert second.status_code == 200
    payload = second.json()
    assert payload["inserted"] == []
    assert sorted(payload["skipped"]) == ["sample-AAPL-2022-10K", "sample-AAPL-2023-10K"]


def test_seed_creates_filings_and_chunks_directly(sqlite_session) -> None:
    result = seed_sample_filings(sqlite_session)
    sqlite_session.commit()

    filings = sqlite_session.scalars(select(Filing)).all()
    chunks = sqlite_session.scalars(select(DocumentChunk)).all()

    assert len(result.inserted) == 2
    assert {filing.fiscal_year for filing in filings} == {2022, 2023}
    assert all(chunk.section_name == "Risk Factors" for chunk in chunks)

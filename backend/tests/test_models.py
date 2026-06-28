from app.db.models import Company, DocumentChunk, Filing, QueryLog


def test_model_table_names_are_stable() -> None:
    assert Company.__tablename__ == "companies"
    assert Filing.__tablename__ == "filings"
    assert DocumentChunk.__tablename__ == "document_chunks"
    assert QueryLog.__tablename__ == "query_logs"

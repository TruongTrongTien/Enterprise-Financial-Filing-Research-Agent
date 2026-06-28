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

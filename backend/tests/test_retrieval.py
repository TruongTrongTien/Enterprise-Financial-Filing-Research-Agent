from app.services.retrieval import format_citation, score_text


def test_score_text_rewards_shared_terms() -> None:
    score = score_text("supply chain risk", "Supply chain disruption remains a risk.")

    assert score > 0


def test_format_citation_returns_stable_shape() -> None:
    citation = format_citation(7, "Risk Factors", "https://www.sec.gov/example")

    assert citation.chunk_id == 7
    assert citation.section_name == "Risk Factors"
    assert citation.source_url == "https://www.sec.gov/example"

from app.services.qa import answer_question
from app.services.retrieval import RetrievedChunk


def test_answer_question_returns_limitation_without_chunks() -> None:
    result = answer_question("What are the risks?", [])

    assert result.answer == "I do not have enough filing evidence to answer this question."
    assert result.confidence == "low"
    assert result.limitations == ["No relevant filing chunks were retrieved."]


def test_answer_question_uses_retrieved_context() -> None:
    chunks = [
        RetrievedChunk(
            chunk_id=1,
            filing_id=10,
            section_name="Risk Factors",
            text="Supply chain disruption may affect product availability.",
            source_url="https://www.sec.gov/example",
            score=1.0,
        )
    ]

    result = answer_question("What supply chain risks are mentioned?", chunks)

    assert "Supply chain disruption" in result.answer
    assert result.citations[0].chunk_id == 1
    assert result.confidence == "medium"

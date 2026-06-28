from fastapi.testclient import TestClient

from app.main import app
from app.services.qa import answer_question
from app.services.retrieval import RetrievedChunk

client = TestClient(app)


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


def test_create_question_route_returns_current_limitation_response() -> None:
    response = client.post(
        "/questions",
        json={
            "ticker": "AAPL",
            "filing_id": 1,
            "question": "What are the risks?",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "answer": "I do not have enough filing evidence to answer this question.",
        "citations": [],
        "confidence": "low",
        "limitations": ["No relevant filing chunks were retrieved."],
    }


def test_questions_route_allows_localhost_frontend_preflight() -> None:
    response = client.options(
        "/questions",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"

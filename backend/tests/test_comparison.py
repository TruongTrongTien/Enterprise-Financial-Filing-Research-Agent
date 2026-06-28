from fastapi.testclient import TestClient

from app.main import app
from app.services.comparison import compare_risk_factors
from app.services.retrieval import RetrievedChunk


client = TestClient(app)


def test_compare_risk_factors_detects_added_ai_theme() -> None:
    base_chunks = [
        RetrievedChunk(
            1,
            2022,
            "Risk Factors",
            "Supply chain disruption risk.",
            "https://base",
            1.0,
        )
    ]
    comparison_chunks = [
        RetrievedChunk(
            2,
            2023,
            "Risk Factors",
            "Supply chain disruption and artificial intelligence regulation risk.",
            "https://comparison",
            1.0,
        )
    ]

    themes = compare_risk_factors(base_chunks, comparison_chunks)

    assert any(theme.theme == "artificial intelligence" for theme in themes)
    assert any(theme.classification == "added" for theme in themes)


def test_compare_risk_factors_endpoint_returns_limitation() -> None:
    response = client.post(
        "/comparisons/risk-factors",
        json={
            "ticker": "aapl",
            "base_filing_id": 1,
            "comparison_filing_id": 2,
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "themes": [],
        "limitations": [
            "Comparison retrieval for ticker AAPL is not connected to the database in this task."
        ],
    }

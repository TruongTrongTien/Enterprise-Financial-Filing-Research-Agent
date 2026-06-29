from collections.abc import Iterator

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.db.base import Base
from app.db.session import get_session
from app.main import app


engine = create_engine("sqlite+pysqlite:///file::memory:?cache=shared&uri=true")
Base.metadata.create_all(engine)


def override_get_session() -> Iterator[Session]:
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()


app.dependency_overrides[get_session] = override_get_session

client = TestClient(app)


def test_chat_route_returns_agent_response_shape() -> None:
    response = client.post(
        "/chat",
        json={"conversation_id": None, "message": "Compare Apple AI risks between 2022 and 2023."},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["conversation_id"]
    assert "assistant_message" in payload
    assert "citations" in payload
    assert "verification" in payload
    assert "technical_trace" in payload
    assert "memory" in payload
    assert "limitations" in payload


def test_chat_route_allows_localhost_frontend_preflight() -> None:
    response = client.options(
        "/chat",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"

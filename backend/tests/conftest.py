import os

# Isolate tests from any local .env so the app does not try to connect to
# Postgres or call a real Azure OpenAI deployment.
os.environ["DATABASE_URL"] = "sqlite+pysqlite:///:memory:"
os.environ["AZURE_OPENAI_ENDPOINT"] = ""
os.environ["AZURE_OPENAI_API_KEY"] = ""
os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"] = ""

from collections.abc import Iterator  # noqa: E402

import pytest  # noqa: E402
from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from app.db.base import Base  # noqa: E402


@pytest.fixture()
def sqlite_session() -> Iterator[Session]:
    engine = create_engine("sqlite+pysqlite:///:memory:")
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

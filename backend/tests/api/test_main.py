import sqlite3

from fastapi.testclient import TestClient
from sqlalchemy.engine import URL

from app.core.config import settings
from app.main import app

client = TestClient(app)


def test_startup_creates_and_seeds_database(tmp_path, monkeypatch):
    database_path = tmp_path / "fresh.sqlite"
    monkeypatch.setattr(
        settings,
        "DATABASE_URL",
        URL.create("sqlite+aiosqlite", database=str(database_path)).render_as_string(
            hide_password=False
        ),
    )

    with TestClient(app) as startup_client:
        assert startup_client.get("/health").status_code == 200

    with sqlite3.connect(database_path) as connection:
        version = connection.execute(
            "SELECT version_num FROM alembic_version"
        ).fetchone()[0]
        category_count = connection.execute(
            'SELECT COUNT(*) FROM "Kategoria"'
        ).fetchone()[0]
        topic_count = connection.execute(
            'SELECT COUNT(*) FROM "Temat"'
        ).fetchone()[0]
        question_count = connection.execute(
            'SELECT COUNT(*) FROM "Pytanie_ABCD"'
        ).fetchone()[0]

    assert version == "12"
    assert category_count == 8
    assert topic_count == 82
    assert question_count == 164


def test_root():
    response = client.get("/")
    assert response.status_code == 200

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    
def test_not_found():
    response = client.get("/this-route-definitely-does-not-exist")
    assert response.status_code == 404
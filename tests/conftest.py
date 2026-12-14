
import pytest
import database


@pytest.fixture
def temp_database(tmp_path, monkeypatch):
    db_path = tmp_path / "test_goal_tracker.db"

    monkeypatch.setattr(database, "DB_PATH", db_path)

    database.initialize_database()

    return db_path

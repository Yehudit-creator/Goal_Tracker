
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "goal_tracker.db"


def initialize_database():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS goals (
            name TEXT PRIMARY KEY,
            description TEXT NOT NULL,
            progress INTEGER NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def insert_goal(goal):
    connection = sqlite3.connect(DB_PATH)

    created_at = datetime.now(timezone.utc).isoformat()

    connection.execute(
        """
        INSERT INTO goals (name, description, progress, status, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            goal.name,
            goal.description,
            goal.progress,
            goal.status,
            created_at
        )
    )

    connection.commit()
    connection.close()


def get_goal_by_name(name: str):
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    row = connection.execute(
        "SELECT name, description, progress, status FROM goals WHERE name = ?",
        (name,)
    ).fetchone()

    connection.close()

    if row is None:
        return None

    return dict(row)

def get_all_goals():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    rows = connection.execute(
        """
        SELECT name, description, progress, status
        FROM goals
        ORDER BY created_at DESC
        LIMIT 50
        """
    ).fetchall()

    connection.close()

    return [dict(row) for row in rows]

def update_goal(name: str, progress: int, status: str):
    connection = sqlite3.connect(DB_PATH)

    connection.execute(
        """
        UPDATE goals
        SET progress = ?, status = ?
        WHERE name = ?
        """,
        (progress, status, name)
    )

    connection.commit()
    connection.close()

def delete_goal(name: str):
    connection = sqlite3.connect(DB_PATH)

    connection.execute(
        """
        DELETE FROM goals
        WHERE name = ?
        """,
        (name,)
    )

    connection.commit()
    connection.close()
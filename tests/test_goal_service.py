
import pytest

from goal_service import (
    create_goal,
    get_goal,
    get_goals,
    update_progress,
    delete_goal
)


def test_create_goal_success(temp_database):
    result = create_goal("Learn Python", "Complete a Python course")

    assert result["ok"] is True
    assert result["data"]["name"] == "Learn Python"
    assert result["data"]["progress"] == 0


def test_create_goal_with_empty_name(temp_database):
    result = create_goal(" ", "Complete a Python course")

    assert result["ok"] is False
    assert result["error"]["code"] == "INVALID_NAME"


def test_create_duplicate_goal(temp_database):
    create_goal("Learn Python", "Complete a Python course")

    result = create_goal("Learn Python", "Another description")

    assert result["ok"] is False
    assert result["error"]["code"] == "GOAL_ALREADY_EXISTS"


def test_get_goal_success(temp_database):
    create_goal("Learn Python", "Complete a Python course")

    result = get_goal("Learn Python")

    assert result["ok"] is True
    assert result["data"]["name"] == "Learn Python"


def test_get_nonexistent_goal(temp_database):
    result = get_goal("Unknown Goal")

    assert result["ok"] is False
    assert result["error"]["code"] == "GOAL_NOT_FOUND"


def test_update_progress_success(temp_database):
    create_goal("Learn Python", "Complete a Python course", 20)

    result = update_progress("Learn Python", 15)

    assert result["ok"] is True
    assert result["data"]["progress"] == 35


def test_update_progress_to_completed(temp_database):
    create_goal("Learn Python", "Complete a Python course", 90)

    result = update_progress("Learn Python", 10)

    assert result["data"]["progress"] == 100
    assert result["data"]["status"] == "completed"


def test_update_progress_clamps_to_100(temp_database):
    create_goal("Learn Python", "Complete a Python course", 90)

    result = update_progress("Learn Python", 20)

    assert result["data"]["progress"] == 100


def test_update_progress_clamps_to_zero(temp_database):
    create_goal("Learn Python", "Complete a Python course", 10)

    result = update_progress("Learn Python", -20)

    assert result["data"]["progress"] == 0
    assert result["data"]["status"] == "in_progress"


def test_update_progress_with_zero_delta(temp_database):
    create_goal("Learn Python", "Complete a Python course")

    result = update_progress("Learn Python", 0)

    assert result["ok"] is False
    assert result["error"]["code"] == "INVALID_DELTA"


def test_get_goals(temp_database):
    create_goal("Learn Python", "Complete a Python course")
    create_goal("Learn MCP", "Build an MCP server")

    result = get_goals()

    assert result["ok"] is True
    assert len(result["data"]) == 2


def test_delete_goal_success(temp_database):
    create_goal("Learn Python", "Complete a Python course")

    result = delete_goal("Learn Python")

    assert result["ok"] is True
    assert result["data"]["name"] == "Learn Python"

    assert get_goal("Learn Python")["error"]["code"] == "GOAL_NOT_FOUND"

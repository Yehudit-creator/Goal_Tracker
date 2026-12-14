
from database import (
    initialize_database,
    insert_goal,
    get_goal_by_name,
    get_all_goals,
    update_goal,
    delete_goal
)
from models import Goal


def test_insert_and_get_goal(temp_database):
    goal = Goal(
        name="Learn Python",
        description="Complete a Python course",
        progress=30,
        status="in_progress"
    )

    insert_goal(goal)

    result = get_goal_by_name("Learn Python")

    assert result is not None
    assert result["name"] == "Learn Python"
    assert result["progress"] == 30


def test_get_all_goals(temp_database):
    goal = Goal(
        name="Learn Python",
        description="Complete a Python course",
        progress=30,
        status="in_progress"
    )

    insert_goal(goal)

    result = get_all_goals()

    assert len(result) == 1
    assert result[0]["name"] == "Learn Python"


def test_update_goal(temp_database):
    goal = Goal(
        name="Learn Python",
        description="Complete a Python course",
        progress=30,
        status="in_progress"
    )

    insert_goal(goal)
    update_goal("Learn Python", 50, "in_progress")

    result = get_goal_by_name("Learn Python")

    assert result["progress"] == 50


def test_delete_goal(temp_database):
    goal = Goal(
        name="Learn Python",
        description="Complete a Python course",
        progress=30,
        status="in_progress"
    )

    insert_goal(goal)
    delete_goal("Learn Python")

    result = get_goal_by_name("Learn Python")

    assert result is None


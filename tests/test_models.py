
import pytest
from pydantic import ValidationError

from models import Goal


def test_create_valid_goal():
    goal = Goal(
        name="Learn Python",
        description="Complete a Python course",
        progress=30,
        status="in_progress"
    )

    assert goal.name == "Learn Python"
    assert goal.progress == 30


def test_goal_with_empty_name():
    with pytest.raises(ValidationError):
        Goal(
            name=" ",
            description="Complete a Python course",
            progress=30,
            status="in_progress"
        )


def test_goal_with_empty_description():
    with pytest.raises(ValidationError):
        Goal(
            name="Learn Python",
            description=" ",
            progress=30,
            status="in_progress"
        )

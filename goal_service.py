
from models import Goal
from database import (
    insert_goal,
    get_goal_by_name,
    get_all_goals,
    update_goal,
    delete_goal as delete_goal_from_database
)
from error_codes import (
    GOAL_ALREADY_EXISTS,
    GOAL_NOT_FOUND,
    INVALID_NAME,
    INVALID_DESCRIPTION,
    INVALID_PROGRESS,
    INVALID_DELTA
)


def create_goal(name: str, description: str, initial_progress: int = 0):
    # Validate the goal name and description
    name = name.strip()
    description = description.strip()

    if not name:
        return {
            "ok": False,
            "error": {
                "code": INVALID_NAME,
                "message": "Goal name cannot be empty"
            },
            "hint": "Provide a valid goal name"
        }

    if not description:
        return {
            "ok": False,
            "error": {
                "code": INVALID_DESCRIPTION,
                "message": "Goal description cannot be empty"
            },
            "hint": "Provide a valid goal description"
        }

    # Validate the initial progress
    if not isinstance(initial_progress, int) or isinstance(initial_progress, bool) or not 0 <= initial_progress <= 100:
        return {
            "ok": False,
            "error": {
                "code": INVALID_PROGRESS,
                "message": "Progress must be between 0 and 100"
            },
            "hint": "Provide a number between 0 and 100"
        }

    # Check whether the goal already exists
    existing_goal = get_goal_by_name(name)

    if existing_goal is not None:
        return {
            "ok": False,
            "error": {
                "code": GOAL_ALREADY_EXISTS,
                "message": "A goal with this name already exists"
            },
            "hint": "Choose a different goal name"
        }

    # Automatically determine the goal status
    status = "completed" if initial_progress == 100 else "in_progress"

    # Create the Goal model
    goal = Goal(
        name=name,
        description=description,
        progress=initial_progress,
        status=status
    )

    # Save the goal to the database
    insert_goal(goal)

    return {
        "ok": True,
        "data": goal.model_dump()
    }


def get_goal(name: str):
    name = name.strip()

    if not name:
        return {
            "ok": False,
            "error": {
                "code": INVALID_NAME,
                "message": "Goal name cannot be empty"
            },
            "hint": "Provide a valid goal name"
        }

    goal = get_goal_by_name(name)

    if goal is None:
        return {
            "ok": False,
            "error": {
                "code": GOAL_NOT_FOUND,
                "message": "Goal was not found"
            },
            "hint": "Check the goal name"
        }

    return {
        "ok": True,
        "data": goal
    }


def get_goals():
    goals = get_all_goals()

    return {
        "ok": True,
        "data": goals
    }


def update_progress(name: str, delta: int):
    name = name.strip()

    if not name:
        return {
            "ok": False,
            "error": {
                "code": INVALID_NAME,
                "message": "Goal name cannot be empty"
            },
            "hint": "Provide a valid goal name"
        }

    if not isinstance(delta, int) or isinstance(delta, bool) or delta == 0:
        return {
            "ok": False,
            "error": {
                "code": INVALID_DELTA,
                "message": "Delta must be a non-zero integer"
            },
            "hint": "Provide a positive or negative integer"
        }

    goal = get_goal_by_name(name)

    if goal is None:
        return {
            "ok": False,
            "error": {
                "code": GOAL_NOT_FOUND,
                "message": "Goal was not found"
            },
            "hint": "Check the goal name"
        }

    # Keep progress within the 0-100 range
    new_progress = max(0, min(100, goal["progress"] + delta))

    # Automatically update the goal status
    new_status = (
        "completed" if new_progress == 100 else "in_progress"
    )

    update_goal(name, new_progress, new_status)

    updated_goal = get_goal_by_name(name)

    return {
        "ok": True,
        "data": updated_goal
    }


def delete_goal(name: str):
    name = name.strip()

    if not name:
        return {
            "ok": False,
            "error": {
                "code": INVALID_NAME,
                "message": "Goal name cannot be empty"
            },
            "hint": "Provide a valid goal name"
        }

    goal = get_goal_by_name(name)

    if goal is None:
        return {
            "ok": False,
            "error": {
                "code": GOAL_NOT_FOUND,
                "message": "Goal was not found"
            },
            "hint": "Check the goal name"
        }

    delete_goal_from_database(name)

    return {
        "ok": True,
        "data": {
            "message": "Goal deleted successfully",
            "name": name
        }
    }


from fastmcp import FastMCP

from database import initialize_database
from goal_service import create_goal as create_goal_service
from goal_service import get_goal as get_goal_service
from goal_service import get_goals as get_goals_service
from goal_service import update_progress as update_progress_service
from goal_service import delete_goal as delete_goal_service
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("Creating a new goal")

mcp = FastMCP("Goal Tracker")


@mcp.tool(
    description="""
    What:
        Creates a new goal.

    Use when:
        The user wants to add a new goal to the goal tracker.

    Parameters:
        name: Unique name of the goal.
        description: Description of the goal.
        initial_progress: Initial progress from 0 to 100.
                          Defaults to 0.

    Returns:
        A structured response indicating success or failure.
        On success, includes the created goal.
        On failure, includes an error code and a hint.
    """
)
def create_goal(name: str, description: str, initial_progress: int = 0):
    return create_goal_service(name, description, initial_progress)


@mcp.tool(
    description="""
    What:
        Retrieves one goal by its name.

    Use when:
        The user asks for details about a specific goal.

    Parameters:
        name: Name of the goal to retrieve.

    Returns:
        A structured response containing the requested goal
        or an error if the goal was not found.
    """
)
def get_goal(name: str):
    return get_goal_service(name)


@mcp.tool(
    description="""
    What:
        Retrieves the list of saved goals.

    Use when:
        The user wants to see all saved goals.

    Parameters:
        None.

    Returns:
        A structured response containing up to 50 goals,
        ordered from newest to oldest.
    """
)
def get_goals():
    return get_goals_service()


@mcp.tool(
    description="""
    What:
        Increases or decreases the progress of an existing goal.

    Use when:
        The user wants to change the progress of a goal.

    Parameters:
        name: Name of the goal to update.
        delta: Non-zero integer representing the progress change.
               Positive values increase progress.
               Negative values decrease progress.

    Returns:
        A structured response containing the updated goal
        or an error.
    """
)
def update_progress(name: str, delta: int):
    return update_progress_service(name, delta)


@mcp.tool(
    description="""
    What:
        Deletes an existing goal.

    Use when:
        The user explicitly asks to delete a goal.

    Parameters:
        name: Name of the goal to delete.

    Returns:
        A structured response indicating success or failure.
        On success, confirms that the goal was deleted.
        On failure, includes an error code and a hint.
    """
)
def delete_goal(name: str):
    return delete_goal_service(name)


if __name__ == "__main__":
    initialize_database()
    mcp.run()

# Goal Tracker MCP

## Description

A simple single-user goal tracking MCP server.

The server allows users to create, view, update, and delete goals.

Each goal contains:
- Name (unique)
- Description
- Progress (0–100)
- Status (`in_progress` or `completed`)

The status is managed automatically according to the progress.

## Features

- Create a new goal
- Get a specific goal
- List all goals (up to 50)
- Increase or decrease goal progress
- Delete a goal

## Technologies

- Python
- FastMCP
- SQLite
- Pydantic

## Project Structure

- `server.py` – MCP server and tool definitions
- `goal_service.py` – Business logic and validation
- `database.py` – Database operations
- `models.py` – Pydantic data model
- `requirements.txt` – Project dependencies
- `goal_tracker.db` – SQLite database (created automatically)

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd goal_tracker
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment.

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

5. Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Server

The server uses the MCP stdio transport.

Run the server with:

```bash
python server.py
```

## Claude Desktop Configuration

To connect the MCP server to Claude Desktop, add the following configuration to your Claude Desktop config file.

**Windows example:**

```json
{
  "mcpServers": {
    "goal-tracker": {
      "command": "C:\\FULL\\PATH\\TO\\goal_tracker\\.venv\\Scripts\\python.exe",
      "args": [
        "C:\\FULL\\PATH\\TO\\goal_tracker\\server.py"
      ]
    }
  }
}
```

Replace `C:\\FULL\\PATH\\TO\\goal_tracker` with the actual path to your project folder.

**macOS / Linux example:**

```json
{
  "mcpServers": {
    "goal-tracker": {
      "command": "/FULL/PATH/TO/goal_tracker/.venv/bin/python",
      "args": [
        "/FULL/PATH/TO/goal_tracker/server.py"
      ]
    }
  }
}
```

Replace the placeholder paths with the actual project location on your computer.

## Available Tools

1. `create_goal` – Create a new goal.
2. `get_goal` – Get a goal by name.
3. `get_goals` – Get all goals.
4. `update_progress` – Increase or decrease progress.
5. `delete_goal` – Delete a goal.
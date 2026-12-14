
import server


def test_create_goal_tool(monkeypatch):
    def fake_service(name, description, initial_progress):
        return {"ok": True, "data": {"name": name}}

    monkeypatch.setattr(server, "create_goal_service", fake_service)

    result = server.create_goal("Learn Python", "Learn Python basics", 20)

    assert result["ok"] is True
    assert result["data"]["name"] == "Learn Python"


def test_get_goal_tool(monkeypatch):
    def fake_service(name):
        return {"ok": True, "data": {"name": name}}

    monkeypatch.setattr(server, "get_goal_service", fake_service)

    result = server.get_goal("Learn Python")

    assert result["ok"] is True
    assert result["data"]["name"] == "Learn Python"


def test_get_goals_tool(monkeypatch):
    def fake_service():
        return {"ok": True, "data": []}

    monkeypatch.setattr(server, "get_goals_service", fake_service)

    result = server.get_goals()

    assert result == {"ok": True, "data": []}


def test_update_progress_tool(monkeypatch):
    def fake_service(name, delta):
        return {"ok": True, "data": {"progress": 35}}

    monkeypatch.setattr(server, "update_progress_service", fake_service)

    result = server.update_progress("Learn Python", 15)

    assert result["ok"] is True
    assert result["data"]["progress"] == 35


def test_delete_goal_tool(monkeypatch):
    def fake_service(name):
        return {"ok": True, "data": {"name": name}}

    monkeypatch.setattr(server, "delete_goal_service", fake_service)

    result = server.delete_goal("Learn Python")

    assert result["ok"] is True
    assert result["data"]["name"] == "Learn Python"

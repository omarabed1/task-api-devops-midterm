import pytest


def test_create_task_starts_as_todo(client):
    response = client.post("/tasks", json={"title": "Write CI"})
    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["id"], int)
    assert body["title"] == "Write CI"
    assert body["status"] == "todo"


@pytest.mark.parametrize("title", ["", "x" * 121])
def test_create_task_rejects_invalid_title(client, title):
    assert client.post("/tasks", json={"title": title}).status_code == 422


def test_update_task_status(client):
    created = client.post("/tasks", json={"title": "Complete me"})
    assert created.status_code == 201
    task_id = created.json()["id"]
    updated = client.patch(f"/tasks/{task_id}", json={"status": "done"})
    assert updated.status_code == 200
    assert updated.json()["status"] == "done"
    assert client.get("/tasks").json()[0]["status"] == "done"


def test_update_missing_task_returns_404(client):
    assert client.patch("/tasks/999999", json={"status": "done"}).status_code == 404


def test_invalid_status_returns_422(client):
    created = client.post("/tasks", json={"title": "Validate status"})
    task_id = created.json()["id"]
    assert client.patch(f"/tasks/{task_id}", json={"status": "invalid"}).status_code == 422


def test_delete_task(client):
    created = client.post("/tasks", json={"title": "Delete me"})
    task_id = created.json()["id"]
    assert client.delete(f"/tasks/{task_id}").status_code == 204
    assert client.get("/tasks").json() == []
    assert client.delete(f"/tasks/{task_id}").status_code == 404

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_create_and_get_task(client):
    created = client.post("/tasks", json={"title": "Learn GitHub"})
    assert created.status_code == 201
    task = created.get_json()
    assert task == {"id": 1, "title": "Learn GitHub", "done": False}

    fetched = client.get("/tasks/1")
    assert fetched.status_code == 200
    assert fetched.get_json() == task


def test_create_requires_title(client):
    assert client.post("/tasks", json={}).status_code == 400
    assert client.post("/tasks", json={"title": "   "}).status_code == 400
    assert client.post("/tasks", json={"title": 5}).status_code == 400


def test_list_and_filter(client):
    client.post("/tasks", json={"title": "A"})
    client.post("/tasks", json={"title": "B"})
    client.patch("/tasks/1", json={"done": True})

    assert len(client.get("/tasks").get_json()) == 2
    done = client.get("/tasks?done=true").get_json()
    assert [t["title"] for t in done] == ["A"]
    pending = client.get("/tasks?done=false").get_json()
    assert [t["title"] for t in pending] == ["B"]
    assert client.get("/tasks?done=maybe").status_code == 400


def test_update_task(client):
    client.post("/tasks", json={"title": "Old"})
    response = client.patch("/tasks/1", json={"title": "New", "done": True})
    assert response.status_code == 200
    assert response.get_json() == {"id": 1, "title": "New", "done": True}
    assert client.patch("/tasks/1", json={"done": "yes"}).status_code == 400
    assert client.patch("/tasks/99", json={"done": True}).status_code == 404


def test_delete_task(client):
    client.post("/tasks", json={"title": "Temp"})
    assert client.delete("/tasks/1").status_code == 204
    assert client.get("/tasks/1").status_code == 404
    assert client.delete("/tasks/1").status_code == 404

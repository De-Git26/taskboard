"""HTTP routes for the TaskBoard API."""
from flask import Blueprint, current_app, jsonify, request

bp = Blueprint("tasks", __name__)


def store():
    return current_app.config["STORE"]


@bp.get("/health")
def health():
    return jsonify(status="ok")


@bp.get("/tasks")
def list_tasks():
    done = request.args.get("done")
    if done is not None:
        if done.lower() not in ("true", "false"):
            return jsonify(error="done must be true or false"), 400
        done = done.lower() == "true"
    return jsonify(store().list(done))


@bp.post("/tasks")
def create_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return jsonify(error="title is required"), 400
    return jsonify(store().create(title.strip())), 201


@bp.get("/tasks/<int:task_id>")
def get_task(task_id):
    task = store().get(task_id)
    if task is None:
        return jsonify(error="task not found"), 404
    return jsonify(task)


@bp.patch("/tasks/<int:task_id>")
def update_task(task_id):
    data = request.get_json(silent=True) or {}
    fields = {}
    if "title" in data:
        title = data["title"]
        if not isinstance(title, str) or not title.strip():
            return jsonify(error="title must be a non-empty string"), 400
        fields["title"] = title.strip()
    if "done" in data:
        if not isinstance(data["done"], bool):
            return jsonify(error="done must be true or false"), 400
        fields["done"] = data["done"]
    task = store().update(task_id, **fields)
    if task is None:
        return jsonify(error="task not found"), 404
    return jsonify(task)


@bp.delete("/tasks/<int:task_id>")
def delete_task(task_id):
    if not store().delete(task_id):
        return jsonify(error="task not found"), 404
    return "", 204

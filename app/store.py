"""In-memory task storage (a real database replaces this in a later phase)."""
from itertools import count


class TaskStore:
    def __init__(self):
        self._tasks = {}
        self._ids = count(1)

    def list(self, done=None):
        tasks = list(self._tasks.values())
        if done is not None:
            tasks = [t for t in tasks if t["done"] == done]
        return tasks

    def get(self, task_id):
        return self._tasks.get(task_id)

    def create(self, title):
        task_id = next(self._ids)
        task = {"id": task_id, "title": title, "done": False}
        self._tasks[task_id] = task
        return task

    def update(self, task_id, **fields):
        task = self._tasks.get(task_id)
        if task is None:
            return None
        task.update(fields)
        return task

    def delete(self, task_id):
        return self._tasks.pop(task_id, None) is not None

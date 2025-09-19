# task.py

class Task:
    def __init__(self, title, description="", priority=1, completed=False, task_id=None):
        self.id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.completed = completed

    def mark_complete(self):
        self.completed = True

    def update(self, title=None, description=None, priority=None):
        if title:
            self.title = title
        if description:
            self.description = description
        if priority:
            self.priority = priority

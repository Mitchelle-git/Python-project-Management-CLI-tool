# lib/models.py

class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False

    def mark_complete(self):
        self.completed = True

    def to_dict(self):
        return {"title": self.title, "completed": self.completed}

    @staticmethod
    def from_dict(data):
        t = Task(data["title"])
        t.completed = data["completed"]
        return t


class Project:
    def __init__(self, title):
        self.title = title
        self.tasks = []

    def add_task(self, task_title):
        self.tasks.append(Task(task_title))

    def to_dict(self):
        return {
            "title": self.title,
            "tasks": [t.to_dict() for t in self.tasks]
        }

    @staticmethod
    def from_dict(data):
        p = Project(data["title"])
        p.tasks = [Task.from_dict(t) for t in data["tasks"]]
        return p


class User:
    def __init__(self, name):
        self.name = name
        self.projects = []

    def add_project(self, project_title):
        self.projects.append(Project(project_title))

    def to_dict(self):
        return {
            "name": self.name,
            "projects": [p.to_dict() for p in self.projects]
        }

    @staticmethod
    def from_dict(data):
        u = User(data["name"])
        u.projects = [Project.from_dict(p) for p in data["projects"]]
        return u
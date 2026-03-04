# testing/test_main.py
import os
import json
import pytest
from lib.models import User, Project, Task
from lib.data_service import load_data, save_data

TEST_DB = "test_database.json"

# Helper function to override the data file
def set_test_db(monkeypatch):
    monkeypatch.setattr("lib.data_service.DATA_FILE", TEST_DB)
    # Reset test db
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)

@pytest.fixture
def sample_users():
    u1 = User("Alice")
    u1.add_project("Project1")
    u1.projects[0].add_task("Task1")

    u2 = User("Bob")
    u2.add_project("Project2")
    u2.projects[0].add_task("Task2")

    return [u1, u2]

def test_save_and_load_data(monkeypatch, sample_users):
    set_test_db(monkeypatch)
    
    # Save data
    save_data(sample_users)
    assert os.path.exists(TEST_DB)
    
    # Load data
    loaded = load_data()
    assert len(loaded) == 2
    assert loaded[0].name == "Alice"
    assert loaded[0].projects[0].tasks[0].title == "Task1"
    assert loaded[1].name == "Bob"
    assert loaded[1].projects[0].tasks[0].title == "Task2"

def test_add_project_to_user(monkeypatch, sample_users):
    set_test_db(monkeypatch)
    save_data(sample_users)
    users = load_data()
    
    user = next(u for u in users if u.name == "Alice")
    user.add_project("ProjectX")
    save_data(users)
    
    # Reload and verify
    users = load_data()
    alice = next(u for u in users if u.name == "Alice")
    project_titles = [p.title for p in alice.projects]
    assert "ProjectX" in project_titles

def test_add_task_to_project(monkeypatch, sample_users):
    set_test_db(monkeypatch)
    save_data(sample_users)
    users = load_data()
    
    project = users[0].projects[0]  # Alice -> Project1
    project.add_task("NewTask")
    save_data(users)
    
    # Reload and verify
    users = load_data()
    tasks = [t.title for t in users[0].projects[0].tasks]
    assert "NewTask" in tasks

def teardown_module(module):
    # Remove test db file after tests
    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)
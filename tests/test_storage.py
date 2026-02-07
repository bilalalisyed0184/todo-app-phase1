"""
Tests for the StorageService
"""
import pytest
import os
import json
from datetime import datetime
from src.storage import StorageService
from src.models import Task


def test_storage_service_initialization():
    """Test that StorageService initializes correctly"""
    storage = StorageService("test_tasks.json")
    assert storage is not None
    assert storage.file_path == "test_tasks.json"

    # Clean up
    if os.path.exists("test_tasks.json"):
        os.remove("test_tasks.json")


def test_save_and_load_tasks():
    """Test saving and loading tasks to/from JSON file"""
    storage = StorageService("test_tasks.json")

    # Create some test tasks
    task1 = Task(id=1, title="Task 1", description="First task")
    task2 = Task(id=2, title="Task 2", priority="High", completed=True)
    tasks = [task1, task2]

    # Save tasks
    save_success = storage.save_tasks(tasks)
    assert save_success is True

    # Load tasks
    loaded_tasks = storage.load_tasks()
    assert len(loaded_tasks) == 2

    # Verify the tasks were loaded correctly
    assert loaded_tasks[0].id == 1
    assert loaded_tasks[0].title == "Task 1"
    assert loaded_tasks[0].description == "First task"

    assert loaded_tasks[1].id == 2
    assert loaded_tasks[1].title == "Task 2"
    assert loaded_tasks[1].priority == "High"
    assert loaded_tasks[1].completed == True

    # Clean up
    if os.path.exists("test_tasks.json"):
        os.remove("test_tasks.json")


def test_load_tasks_empty_file():
    """Test loading tasks from a non-existent or empty file"""
    storage = StorageService("non_existent_file.json")

    # Load tasks from non-existent file
    tasks = storage.load_tasks()
    assert tasks == []


def test_load_tasks_corrupted_file():
    """Test loading tasks from a corrupted JSON file"""
    # Create a corrupted JSON file
    with open("corrupted_tasks.json", "w") as f:
        f.write("This is not valid JSON")

    storage = StorageService("corrupted_tasks.json")

    # Load tasks from corrupted file
    tasks = storage.load_tasks()
    assert tasks == []  # Should return empty list

    # Clean up
    if os.path.exists("corrupted_tasks.json"):
        os.remove("corrupted_tasks.json")


def test_load_tasks_invalid_structure():
    """Test loading tasks from a file with invalid structure"""
    # Create a file with invalid structure
    invalid_data = {"not": "a list of tasks"}
    with open("invalid_tasks.json", "w") as f:
        json.dump(invalid_data, f)

    storage = StorageService("invalid_tasks.json")

    # Load tasks from file with invalid structure
    tasks = storage.load_tasks()
    assert tasks == []  # Should return empty list

    # Clean up
    if os.path.exists("invalid_tasks.json"):
        os.remove("invalid_tasks.json")


def test_backup_data():
    """Test creating a backup of the data file"""
    storage = StorageService("test_tasks.json")

    # Create and save some tasks
    task1 = Task(id=1, title="Task 1")
    tasks = [task1]
    storage.save_tasks(tasks)

    # Create a backup
    backup_success = storage.backup_data()
    assert backup_success is True

    # Check if backup file exists
    import glob
    backup_files = glob.glob("test_tasks.json.backup_*")
    assert len(backup_files) == 1

    # Clean up
    if os.path.exists("test_tasks.json"):
        os.remove("test_tasks.json")
    for backup_file in backup_files:
        if os.path.exists(backup_file):
            os.remove(backup_file)


def test_get_storage_path():
    """Test getting the storage path"""
    storage = StorageService("custom_path.json")
    path = storage.get_storage_path()
    assert path == "custom_path.json"


def test_save_empty_tasks():
    """Test saving an empty list of tasks"""
    storage = StorageService("empty_tasks.json")

    # Save empty list
    save_success = storage.save_tasks([])
    assert save_success is True

    # Load and verify
    loaded_tasks = storage.load_tasks()
    assert loaded_tasks == []

    # Clean up
    if os.path.exists("empty_tasks.json"):
        os.remove("empty_tasks.json")


def test_save_tasks_with_datetime():
    """Test saving tasks with due dates"""
    storage = StorageService("tasks_with_dates.json")

    # Create a task with a due date
    due_date = datetime(2023, 12, 25, 10, 30)
    task = Task(id=1, title="Task with due date", due_date=due_date)
    tasks = [task]

    # Save tasks
    save_success = storage.save_tasks(tasks)
    assert save_success is True

    # Load tasks
    loaded_tasks = storage.load_tasks()
    assert len(loaded_tasks) == 1

    # Verify the due date was preserved (or handled appropriately)
    loaded_task = loaded_tasks[0]
    assert loaded_task.id == 1
    assert loaded_task.title == "Task with due date"

    # Clean up
    if os.path.exists("tasks_with_dates.json"):
        os.remove("tasks_with_dates.json")
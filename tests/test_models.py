"""
Tests for the Task model
"""
import pytest
from datetime import datetime
from src.models import Task


def test_task_creation():
    """Test creating a task with valid parameters"""
    task = Task(
        id=1,
        title="Test Task",
        description="This is a test task",
        priority="High",
        category="Work",
        due_date=datetime.now(),
        recurring="None"
    )

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "This is a test task"
    assert task.priority == "High"
    assert task.category == "Work"
    assert task.recurring == "None"
    assert task.completed == False


def test_task_creation_required_fields():
    """Test creating a task with only required fields"""
    task = Task(id=1, title="Minimal Task")

    assert task.id == 1
    assert task.title == "Minimal Task"
    assert task.description == ""
    assert task.priority == "Medium"  # Default
    assert task.category == ""
    assert task.recurring == "None"  # Default
    assert task.completed == False  # Default


def test_task_creation_empty_title():
    """Test that creating a task with empty title raises ValueError"""
    try:
        Task(id=1, title="")
        assert False, "Expected ValueError for empty title"
    except ValueError as e:
        assert "Task title cannot be empty" in str(e)


def test_task_creation_invalid_priority():
    """Test that creating a task with invalid priority raises ValueError"""
    try:
        Task(id=1, title="Test Task", priority="Urgent")
        assert False, "Expected ValueError for invalid priority"
    except ValueError as e:
        assert "Priority must be one of: High, Medium, Low" in str(e)


def test_task_creation_invalid_recurring():
    """Test that creating a task with invalid recurring value raises ValueError"""
    try:
        Task(id=1, title="Test Task", recurring="Yearly")
        assert False, "Expected ValueError for invalid recurring value"
    except ValueError as e:
        assert "Recurring must be one of: None, Daily, Weekly, Monthly" in str(e)


def test_task_to_dict():
    """Test converting task to dictionary"""
    due_date = datetime(2023, 12, 25, 10, 30)
    task = Task(
        id=1,
        title="Test Task",
        description="Test Description",
        completed=True,
        priority="High",
        category="Work",
        due_date=due_date,
        recurring="Weekly"
    )

    task_dict = task.to_dict()

    assert task_dict["id"] == 1
    assert task_dict["title"] == "Test Task"
    assert task_dict["description"] == "Test Description"
    assert task_dict["completed"] == True
    assert task_dict["priority"] == "High"
    assert task_dict["category"] == "Work"
    assert task_dict["due_date"] == due_date.isoformat()
    assert task_dict["recurring"] == "Weekly"


def test_task_from_dict():
    """Test creating task from dictionary"""
    due_date = datetime(2023, 12, 25, 10, 30)
    task_data = {
        "id": 1,
        "title": "Test Task",
        "description": "Test Description",
        "completed": True,
        "priority": "High",
        "category": "Work",
        "due_date": due_date.isoformat(),
        "recurring": "Weekly"
    }

    task = Task.from_dict(task_data)

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed == True
    assert task.priority == "High"
    assert task.category == "Work"
    assert task.recurring == "Weekly"


def test_task_str_representation():
    """Test string representation of task"""
    task = Task(
        id=1,
        title="Test Task",
        priority="High",
        category="Work"
    )

    task_str = str(task)
    assert "[❌] 1: Test Task" in task_str
    assert "(Priority: High, Category: Work)" in task_str


def test_task_completion_toggle():
    """Test that task completion status can be toggled"""
    task = Task(id=1, title="Test Task")
    assert task.completed == False

    task.completed = True
    assert task.completed == True

    task.completed = False
    assert task.completed == False
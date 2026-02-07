"""
Todo In-Memory Python Console App
Task service for managing tasks
"""
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from src.models import Task
from src.storage import StorageService
from src.utils import validate_priority, validate_recurring, validate_date


class TaskService:
    """
    Service class for managing tasks with CRUD operations
    """
    def __init__(self):
        """
        Initialize the task service
        """
        self.storage = StorageService()
        self.tasks: List[Task] = self.storage.load_tasks()
        # Auto-increment ID counter
        self._next_id = self._get_next_id()

    def _get_next_id(self) -> int:
        """Get the next available ID for a new task"""
        if not self.tasks:
            return 1
        return max(task.id for task in self.tasks) + 1

    def create_task(self,
                    title: str,
                    description: Optional[str] = None,
                    priority: str = "Medium",
                    category: str = "",
                    due_date: Optional[datetime] = None,
                    recurring: str = "None") -> Task:
        """
        Create a new task with validation

        Args:
            title: Required title of the task
            description: Optional description of the task
            priority: Priority level (High, Medium, Low) (default: Medium)
            category: Category/Tag for the task (default: "")
            due_date: Due date and time (default: None)
            recurring: Recurring pattern (None, Daily, Weekly, Monthly) (default: None)

        Returns:
            Created Task object

        Raises:
            ValueError: If validation fails
        """
        # Validate inputs
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        if priority and not validate_priority(priority):
            raise ValueError(f"Priority must be one of: High, Medium, Low. Got: {priority}")

        if recurring and not validate_recurring(recurring):
            raise ValueError(f"Recurring must be one of: None, Daily, Weekly, Monthly. Got: {recurring}")

        # Create the task
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            priority=priority,
            category=category,
            due_date=due_date,
            recurring=recurring
        )

        # Add to internal list
        self.tasks.append(task)
        self._next_id += 1

        # Persist to storage
        self.storage.save_tasks(self.tasks)

        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks

        Returns:
            List of all Task objects
        """
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID

        Args:
            task_id: ID of the task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, **updates) -> Optional[Task]:
        """
        Update a task with the given ID

        Args:
            task_id: ID of the task to update
            **updates: Fields to update

        Returns:
            Updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        # Validate updates
        if "title" in updates and updates["title"]:
            if not updates["title"].strip():
                raise ValueError("Task title cannot be empty")
            task.title = updates["title"]

        if "description" in updates:
            task.description = updates["description"]

        if "priority" in updates and updates["priority"]:
            if not validate_priority(updates["priority"]):
                raise ValueError(f"Priority must be one of: High, Medium, Low. Got: {updates['priority']}")
            task.priority = updates["priority"]

        if "category" in updates:
            task.category = updates["category"]

        if "due_date" in updates:
            task.due_date = updates["due_date"]

        if "recurring" in updates and updates["recurring"]:
            if not validate_recurring(updates["recurring"]):
                raise ValueError(f"Recurring must be one of: None, Daily, Weekly, Monthly. Got: {updates['recurring']}")
            task.recurring = updates["recurring"]

        if "completed" in updates:
            task.completed = updates["completed"]

        # Persist to storage
        self.storage.save_tasks(self.tasks)

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        self.tasks.remove(task)

        # Persist to storage
        self.storage.save_tasks(self.tasks)

        return True

    def toggle_completion(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task

        Args:
            task_id: ID of the task to toggle

        Returns:
            Updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        task.completed = not task.completed

        # If the task is recurring and just completed, create a new instance
        if task.completed and task.recurring != "None":
            self._handle_recurring_completion(task)

        # Persist to storage
        self.storage.save_tasks(self.tasks)

        return task

    def _handle_recurring_completion(self, completed_task: Task):
        """
        Handle recurring task completion by creating a new instance

        Args:
            completed_task: The task that was just completed
        """
        if completed_task.recurring == "None":
            return

        # Use the Task's method to get the next occurrence
        next_task = completed_task.get_next_occurrence()
        if next_task:
            # Assign the next available ID
            next_task.id = self._next_id
            self.tasks.append(next_task)
            self._next_id += 1

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Search tasks by keyword in title

        Args:
            keyword: Keyword to search for in task titles

        Returns:
            List of matching Task objects
        """
        if not keyword:
            return []

        keyword_lower = keyword.lower()
        matching_tasks = []

        for task in self.tasks:
            if keyword_lower in task.title.lower():
                matching_tasks.append(task)

        return matching_tasks

    def filter_tasks(self, completed: Optional[bool] = None, priority: Optional[str] = None, category: Optional[str] = None) -> List[Task]:
        """
        Filter tasks by completion status, priority, and/or category

        Args:
            completed: Filter by completion status (True/False/None)
            priority: Filter by priority (High/Medium/Low/None)
            category: Filter by category (string/None)

        Returns:
            List of matching Task objects
        """
        filtered_tasks = self.tasks

        if completed is not None:
            filtered_tasks = [task for task in filtered_tasks if task.completed == completed]

        if priority is not None:
            filtered_tasks = [task for task in filtered_tasks if task.priority == priority]

        if category is not None:
            filtered_tasks = [task for task in filtered_tasks if task.category.lower() == category.lower()]

        return filtered_tasks

    def sort_tasks(self, sort_by: str = "id", ascending: bool = True) -> List[Task]:
        """
        Sort tasks by the specified field

        Args:
            sort_by: Field to sort by (id, due_date, priority, title)
            ascending: Sort order (True for ascending, False for descending)

        Returns:
            List of sorted Task objects
        """
        if sort_by not in ["id", "due_date", "priority", "title"]:
            raise ValueError(f"Invalid sort field: {sort_by}. Must be one of: id, due_date, priority, title")

        # Define sort key function
        def sort_key(task):
            if sort_by == "id":
                return task.id
            elif sort_by == "due_date":
                # Handle None values by returning a default date
                return task.due_date or datetime.min
            elif sort_by == "priority":
                # Define priority order for sorting
                priority_order = {"High": 0, "Medium": 1, "Low": 2}
                return priority_order.get(task.priority, 3)
            elif sort_by == "title":
                return task.title.lower()  # Case-insensitive sorting
            else:
                return task.id

        return sorted(self.tasks, key=sort_key, reverse=not ascending)
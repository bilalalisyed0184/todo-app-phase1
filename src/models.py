"""
Todo In-Memory Python Console App
Data models
"""
from datetime import datetime, timedelta
from typing import Optional, Dict, Any


class Task:
    """
    Represents a single task in the todo application
    """
    def __init__(self,
                 id: int,
                 title: str,
                 description: Optional[str] = None,
                 completed: bool = False,
                 priority: str = "Medium",
                 category: Optional[str] = "",
                 due_date: Optional[datetime] = None,
                 recurring: str = "None"):
        """
        Initialize a new task

        Args:
            id: Unique identifier for the task
            title: Required title of the task
            description: Optional description of the task
            completed: Whether the task is completed (default: False)
            priority: Priority level (High, Medium, Low) (default: Medium)
            category: Category/Tag for the task (default: "")
            due_date: Due date and time (default: None)
            recurring: Recurring pattern (None, Daily, Weekly, Monthly) (default: None)
        """
        self.id = id
        self.title = title
        self.description = description or ""
        self.completed = completed
        self.priority = priority
        self.category = category or ""
        self.due_date = due_date
        self.recurring = recurring

        # Validate the task attributes
        self._validate()

    def _validate(self):
        """Validate task attributes according to specification"""
        # Title must not be empty
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")

        # Priority must be one of the allowed values
        if self.priority not in ["High", "Medium", "Low"]:
            raise ValueError(f"Priority must be one of: High, Medium, Low. Got: {self.priority}")

        # Recurring must be one of the allowed values
        if self.recurring not in ["None", "Daily", "Weekly", "Monthly"]:
            raise ValueError(f"Recurring must be one of: None, Daily, Weekly, Monthly. Got: {self.recurring}")

    def to_dict(self) -> Dict[str, Any]:
        """Convert task to dictionary for JSON serialization"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "priority": self.priority,
            "category": self.category,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "recurring": self.recurring
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """Create a Task instance from dictionary data"""
        due_date = None
        if data.get("due_date"):
            try:
                due_date = datetime.fromisoformat(data["due_date"])
            except ValueError:
                # If the date format is invalid, set to None
                due_date = None

        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False),
            priority=data.get("priority", "Medium"),
            category=data.get("category", ""),
            due_date=due_date,
            recurring=data.get("recurring", "None")
        )

    def __str__(self) -> str:
        """String representation of the task"""
        status = "✔" if self.completed else "❌"
        due_str = f", Due: {self.due_date.strftime('%Y-%m-%d %H:%M')}" if self.due_date else ""
        return f"[{status}] {self.id}: {self.title} (Priority: {self.priority}, Category: {self.category}{due_str})"

    def get_next_occurrence(self) -> Optional['Task']:
        """
        Get the next occurrence of a recurring task based on the recurrence pattern

        Returns:
            New Task instance with updated due date if recurring, None otherwise
        """
        if self.recurring == "None" or not self.due_date:
            return None

        # Calculate next due date based on recurring pattern
        next_due_date = None
        if self.recurring == "Daily":
            next_due_date = self.due_date + timedelta(days=1)
        elif self.recurring == "Weekly":
            next_due_date = self.due_date + timedelta(weeks=1)
        elif self.recurring == "Monthly":
            # This is a simplified monthly calculation
            # In a real app, you'd want to handle month boundaries properly
            next_due_date = self.due_date + timedelta(days=30)

        # Create a new task with the same properties but reset completion
        new_task = Task(
            id=-1,  # Will be updated by the service
            title=self.title,
            description=self.description,
            completed=False,  # Reset to incomplete
            priority=self.priority,
            category=self.category,
            due_date=next_due_date,
            recurring=self.recurring
        )

        return new_task
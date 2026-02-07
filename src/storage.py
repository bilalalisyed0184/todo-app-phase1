"""
Todo In-Memory Python Console App
Storage service for JSON file operations
"""
import json
import os
from typing import List, Dict, Any
from src.models import Task


class StorageService:
    """
    Handles storage and retrieval of tasks to/from JSON file
    """
    def __init__(self, file_path: str = "data/tasks.json"):
        """
        Initialize the storage service

        Args:
            file_path: Path to the JSON file for storing tasks
        """
        self.file_path = file_path
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

    def save_tasks(self, tasks: List[Task]) -> bool:
        """
        Save a list of tasks to the JSON file

        Args:
            tasks: List of Task objects to save

        Returns:
            True if save was successful, False otherwise
        """
        try:
            # Convert tasks to dictionaries for JSON serialization
            tasks_data = [task.to_dict() for task in tasks]

            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(tasks_data, f, indent=2, ensure_ascii=False)

            return True
        except Exception as e:
            print(f"Error saving tasks to {self.file_path}: {str(e)}")
            return False

    def load_tasks(self) -> List[Task]:
        """
        Load tasks from the JSON file

        Returns:
            List of Task objects loaded from the file, or empty list if file doesn't exist or is corrupted
        """
        if not os.path.exists(self.file_path):
            return []

        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                tasks_data = json.load(f)

            if not isinstance(tasks_data, list):
                print(f"Warning: {self.file_path} does not contain a list of tasks")
                return []

            tasks = []
            for task_data in tasks_data:
                if not isinstance(task_data, dict):
                    print(f"Warning: Skipping invalid task data: {task_data}")
                    continue

                try:
                    task = Task.from_dict(task_data)
                    tasks.append(task)
                except Exception as e:
                    print(f"Warning: Skipping invalid task data {task_data}: {str(e)}")
                    continue

            return tasks
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON from {self.file_path}: {str(e)}")
            return []
        except Exception as e:
            print(f"Error loading tasks from {self.file_path}: {str(e)}")
            return []

    def backup_data(self) -> bool:
        """
        Create a backup of the current data file

        Returns:
            True if backup was successful, False otherwise
        """
        if not os.path.exists(self.file_path):
            return False

        try:
            # Create backup with timestamp
            import datetime
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = f"{self.file_path}.backup_{timestamp}"

            with open(self.file_path, 'r', encoding='utf-8') as src:
                data = src.read()

            with open(backup_path, 'w', encoding='utf-8') as dst:
                dst.write(data)

            return True
        except Exception as e:
            print(f"Error creating backup of {self.file_path}: {str(e)}")
            return False

    def get_storage_path(self) -> str:
        """
        Get the current storage file path

        Returns:
            String path to the storage file
        """
        return self.file_path
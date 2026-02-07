"""
Todo In-Memory Python Console App
Main application entry point
"""
import os
import sys
from datetime import datetime, timedelta
from src.services.task_service import TaskService
from src.utils import validate_date, sanitize_input


class TodoApp:
    """
    Main application class for the Todo console app
    """
    def __init__(self):
        """Initialize the application"""
        # Create data directory if it doesn't exist
        os.makedirs("data", exist_ok=True)

        # Initialize the task service
        self.task_service = TaskService()

    def display_menu(self):
        """Display the main menu options"""
        print("\n" + "="*50)
        print("TODO APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Task Completion")
        print("6. Search / Filter Tasks")
        print("7. Sort Tasks")
        print("8. Exit")
        print("="*50)

    def get_user_choice(self):
        """Get and validate user menu choice"""
        try:
            choice = input("Enter your choice (1-8): ").strip()
            if not choice:
                return None
            choice_num = int(choice)
            if 1 <= choice_num <= 8:
                return choice_num
            else:
                print("Invalid choice. Please enter a number between 1 and 8.")
                return None
        except ValueError:
            print("Invalid input. Please enter a number.")
            return None

    def add_task(self):
        """Add a new task"""
        print("\n--- ADD TASK ---")

        try:
            # Get required title
            title = input("Enter task title: ").strip()
            if not title:
                print("Task title cannot be empty!")
                return

            # Get optional description
            description = input("Enter task description (optional): ").strip()
            description = description if description else None

            # Get priority
            print("Select priority (1: High, 2: Medium, 3: Low): ")
            priority_choice = input("Enter choice (1-3): ").strip()
            priority_map = {"1": "High", "2": "Medium", "3": "Low"}
            priority = priority_map.get(priority_choice, "Medium")

            # Get category
            category = input("Enter category (optional): ").strip()
            category = category if category else ""

            # Get due date
            due_date_str = input("Enter due date (YYYY-MM-DD or YYYY-MM-DD HH:MM, optional): ").strip()
            due_date = validate_date(due_date_str) if due_date_str else None
            if due_date_str and not due_date:
                print("Invalid date format. Date will not be set.")
                due_date = None

            # Get recurring pattern
            print("Select recurring pattern (1: None, 2: Daily, 3: Weekly, 4: Monthly): ")
            recurring_choice = input("Enter choice (1-4): ").strip()
            recurring_map = {"1": "None", "2": "Daily", "3": "Weekly", "4": "Monthly"}
            recurring = recurring_map.get(recurring_choice, "None")

            # Create the task
            task = self.task_service.create_task(
                title=title,
                description=description,
                priority=priority,
                category=category,
                due_date=due_date,
                recurring=recurring
            )

            print(f"Task '{task.title}' added successfully with ID {task.id}!")

        except ValueError as e:
            print(f"Error: {str(e)}")
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def view_tasks(self):
        """View all tasks"""
        print("\n--- ALL TASKS ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found. Add some tasks to get started!")
            return

        # Display each task
        for task in tasks:
            print(task)

    def update_task(self):
        """Update an existing task"""
        print("\n--- UPDATE TASK ---")

        try:
            # Get task ID
            task_id_str = input("Enter task ID to update: ").strip()
            if not task_id_str:
                print("Task ID cannot be empty!")
                return

            try:
                task_id = int(task_id_str)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                return

            # Check if task exists
            task = self.task_service.get_task_by_id(task_id)
            if not task:
                print(f"No task found with ID {task_id}.")
                return

            print(f"Updating task: {task.title}")

            # Get new values (or keep existing ones)
            new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep): ").strip()
            if not new_title:
                new_title = task.title

            new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep): ").strip()
            if new_description == "":
                new_description = task.description if task.description else ""

            print(f"Current priority: {task.priority}")
            print("Select new priority (1: High, 2: Medium, 3: Low, press Enter to keep current): ")
            priority_choice = input("Enter choice (1-3, or Enter): ").strip()
            priority_map = {"1": "High", "2": "Medium", "3": "Low"}
            new_priority = priority_map.get(priority_choice, task.priority)

            new_category = input(f"Enter new category (current: '{task.category}', press Enter to keep): ").strip()
            if not new_category:
                new_category = task.category

            due_date_str = input(f"Enter new due date (current: {task.due_date}, press Enter to keep, or 'none' to clear): ").strip()
            if due_date_str.lower() == "none":
                new_due_date = None
            elif not due_date_str:
                new_due_date = task.due_date
            else:
                new_due_date = validate_date(due_date_str)
                if not new_due_date:
                    print("Invalid date format. Keeping current due date.")
                    new_due_date = task.due_date

            print(f"Current recurring: {task.recurring}")
            print("Select new recurring pattern (1: None, 2: Daily, 3: Weekly, 4: Monthly, press Enter to keep current): ")
            recurring_choice = input("Enter choice (1-4, or Enter): ").strip()
            recurring_map = {"1": "None", "2": "Daily", "3": "Weekly", "4": "Monthly"}
            new_recurring = recurring_map.get(recurring_choice, task.recurring)

            # Update the task
            updated_task = self.task_service.update_task(
                task_id=task_id,
                title=new_title,
                description=new_description,
                priority=new_priority,
                category=new_category,
                due_date=new_due_date,
                recurring=new_recurring
            )

            if updated_task:
                print(f"Task '{updated_task.title}' updated successfully!")
            else:
                print("Failed to update task.")

        except ValueError as e:
            print(f"Error: {str(e)}")
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def delete_task(self):
        """Delete a task"""
        print("\n--- DELETE TASK ---")

        try:
            # Get task ID
            task_id_str = input("Enter task ID to delete: ").strip()
            if not task_id_str:
                print("Task ID cannot be empty!")
                return

            try:
                task_id = int(task_id_str)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                return

            # Confirm deletion
            task = self.task_service.get_task_by_id(task_id)
            if not task:
                print(f"No task found with ID {task_id}.")
                return

            confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").strip().lower()
            if confirm not in ['y', 'yes']:
                print("Task deletion cancelled.")
                return

            # Delete the task
            if self.task_service.delete_task(task_id):
                print(f"Task with ID {task_id} deleted successfully!")
            else:
                print("Failed to delete task.")

        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def toggle_completion(self):
        """Toggle task completion status"""
        print("\n--- TOGGLE TASK COMPLETION ---")

        try:
            # Get task ID
            task_id_str = input("Enter task ID to toggle: ").strip()
            if not task_id_str:
                print("Task ID cannot be empty!")
                return

            try:
                task_id = int(task_id_str)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                return

            # Toggle completion
            task = self.task_service.toggle_completion(task_id)
            if task:
                status = "completed" if task.completed else "pending"
                print(f"Task '{task.title}' marked as {status}!")
            else:
                print(f"No task found with ID {task_id}.")

        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def search_filter_tasks(self):
        """Search and filter tasks"""
        print("\n--- SEARCH / FILTER TASKS ---")

        try:
            # Get filter criteria
            keyword = input("Enter keyword to search in title (or press Enter to skip): ").strip()
            if keyword == "":
                keyword = None

            print("Filter by completion status (1: Completed, 2: Pending, 3: All, press Enter to skip): ")
            status_choice = input("Enter choice (1-3, or Enter): ").strip()
            status_map = {"1": True, "2": False, "3": None}
            completed = status_map.get(status_choice, None)

            print("Filter by priority (1: High, 2: Medium, 3: Low, 4: All, press Enter to skip): ")
            priority_choice = input("Enter choice (1-4, or Enter): ").strip()
            priority_map = {"1": "High", "2": "Medium", "3": "Low", "4": None}
            priority = priority_map.get(priority_choice, None)

            category = input("Enter category to filter (or press Enter to skip): ").strip()
            if category == "":
                category = None

            # Apply filters
            if keyword:
                tasks = self.task_service.search_tasks(keyword)
            else:
                tasks = self.task_service.get_all_tasks()

            if completed is not None or priority is not None or category is not None:
                tasks = self.task_service.filter_tasks(
                    completed=completed,
                    priority=priority,
                    category=category
                )

            # Display results
            if not tasks:
                print("No tasks match your criteria.")
                return

            print(f"\nFound {len(tasks)} matching task(s):")
            for task in tasks:
                print(task)

        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def sort_tasks(self):
        """Sort tasks"""
        print("\n--- SORT TASKS ---")

        try:
            print("Sort by (1: ID, 2: Due Date, 3: Priority, 4: Title): ")
            sort_choice = input("Enter choice (1-4): ").strip()
            sort_map = {"1": "id", "2": "due_date", "3": "priority", "4": "title"}
            sort_by = sort_map.get(sort_choice, "id")

            print("Sort order (1: Ascending, 2: Descending): ")
            order_choice = input("Enter choice (1-2): ").strip()
            ascending = order_choice != "2"

            # Sort tasks
            sorted_tasks = self.task_service.sort_tasks(sort_by=sort_by, ascending=ascending)

            # Display results
            if not sorted_tasks:
                print("No tasks to display.")
                return

            print(f"\nTasks sorted by {sort_by} ({'ascending' if ascending else 'descending'}):")
            for task in sorted_tasks:
                print(task)

        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def show_reminders(self):
        """Show tasks with due dates that are near or overdue"""
        current_time = datetime.now()
        upcoming_tasks = []
        overdue_tasks = []

        for task in self.task_service.get_all_tasks():
            if task.due_date:
                # Check if the task is overdue
                if task.due_date < current_time and not task.completed:
                    overdue_tasks.append(task)
                # Check if the task is due within the next 24 hours
                elif task.due_date >= current_time and task.due_date <= current_time + timedelta(hours=24) and not task.completed:
                    upcoming_tasks.append(task)

        # Display reminders if any exist
        if overdue_tasks:
            print("\n⚠️  OVERDUE TASKS ⚠️")
            print("-" * 30)
            for task in overdue_tasks:
                time_diff = current_time - task.due_date
                print(f"[❌] {task.id}: {task.title} (OVERDUE by {time_diff.days} days {time_diff.seconds // 3600} hours)")

        if upcoming_tasks:
            print("\n🔔 UPCOMING TASKS 🔔")
            print("-" * 30)
            for task in upcoming_tasks:
                time_diff = task.due_date - current_time
                hours = time_diff.seconds // 3600
                minutes = (time_diff.seconds % 3600) // 60
                print(f"[⏰] {task.id}: {task.title} (due in {time_diff.days} days {hours} hours {minutes} minutes)")

    def run(self):
        """Main application loop"""
        print("Welcome to your personal task manager!")

        # Show initial reminders
        self.show_reminders()

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_task()
            elif choice == 2:
                self.view_tasks()
            elif choice == 3:
                self.update_task()
            elif choice == 4:
                self.delete_task()
            elif choice == 5:
                self.toggle_completion()
            elif choice == 6:
                self.search_filter_tasks()
            elif choice == 7:
                self.sort_tasks()
            elif choice == 8:
                print("Thank you for using the Todo application. Goodbye!")
                break
            else:
                print("Invalid choice, please try again.")

            # Show reminders after each action (except exit)
            if choice != 8:
                self.show_reminders()


def main():
    """Main application entry point"""
    print("Todo In-Memory Python Console App")

    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
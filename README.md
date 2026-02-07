# Todo In-Memory Python Console App

A simple, console-based todo application built in Python that allows users to manage tasks with features like adding, viewing, updating, deleting, and marking tasks as complete. The application includes search, filter, sort capabilities, due dates, recurring tasks, and reminder functionality.

## Features

- **Add Tasks**: Create tasks with title, description, priority, category, due date, and recurring pattern
- **View Tasks**: Display all tasks with their details
- **Update Tasks**: Modify existing task properties
- **Delete Tasks**: Remove tasks with confirmation
- **Toggle Completion**: Mark tasks as complete/incomplete
- **Search & Filter**: Find tasks by keyword, completion status, priority, or category
- **Sort Tasks**: Sort by due date, priority, or title
- **Due Dates**: Set and track task due dates
- **Recurring Tasks**: Create tasks that repeat daily, weekly, or monthly
- **Reminders**: Get notifications for overdue and upcoming tasks
- **Data Persistence**: Tasks are saved to and loaded from a JSON file

## Requirements

- Python 3.11 or higher

## Installation

1. Clone or download the repository
2. Navigate to the project directory
3. The application is ready to run (no additional dependencies required)

## Usage

Run the application with:

```bash
python src/main.py
```

The application will present a menu with the following options:

1. **Add Task**: Create a new task with various properties
2. **View All Tasks**: Display all existing tasks
3. **Update Task**: Modify an existing task
4. **Delete Task**: Remove a task (with confirmation)
5. **Toggle Task Completion**: Mark a task as complete/incomplete
6. **Search / Filter Tasks**: Find tasks based on criteria
7. **Sort Tasks**: Organize tasks by various fields
8. **Exit**: Close the application

## Data Model

Each task contains the following properties:

- **ID**: Unique identifier (auto-incremented)
- **Title**: Required task title
- **Description**: Optional task description
- **Completed**: Boolean indicating completion status (default: False)
- **Priority**: Task priority level (High, Medium, Low) (default: Medium)
- **Category**: Optional category/tag for organization
- **Due Date**: Optional due date and time
- **Recurring**: Recurring pattern (None, Daily, Weekly, Monthly) (default: None)

## File Structure

```
hackathon-todo/
├── src/
│   ├── main.py          # Main application entry point
│   ├── models.py        # Task data model
│   ├── utils.py         # Utility functions
│   ├── storage.py       # JSON file storage service
│   └── services/
│       └── task_service.py  # Task management service
├── data/
│   └── tasks.json       # Persistent task storage
├── tests/               # Test files
├── README.md           # This file
└── .gitignore          # Git ignore file
```

## Data Persistence

Tasks are automatically saved to `data/tasks.json` after every change and loaded when the application starts. The file is created automatically if it doesn't exist.

## Error Handling

The application includes comprehensive error handling to prevent crashes:

- Input validation for all user inputs
- Proper error messages for invalid operations
- Graceful handling of file I/O errors
- Validation of task properties during creation and updates

## Recurring Tasks

When a recurring task is marked as complete, a new instance of the task is automatically created based on the recurring pattern:

- **Daily**: New task created for the next day
- **Weekly**: New task created for the same day next week
- **Monthly**: New task created for approximately the same day next month

## Contributing

This application was generated as part of a specification-driven development process. All features were implemented according to the original requirements with no additional features added.

## License

This project is created for educational and demonstration purposes.# todo-app-phase1

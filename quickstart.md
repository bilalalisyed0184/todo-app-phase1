# Quickstart Guide: Todo In-Memory Python Console App

## Overview
This guide provides instructions for setting up and running the Todo console application.

## Prerequisites
- Python 3.11 or higher
- Console/terminal access

## Setup Instructions

### 1. Clone or Create Project Structure
```
hackathon-todo/
├── src/
│   ├── main.py
│   ├── models.py
│   ├── utils.py
│   ├── storage.py
│   └── services/
│       └── task_service.py
├── data/
│   └── tasks.json
├── tests/
│   ├── test_models.py
│   ├── test_storage.py
│   └── test_task_service.py
├── README.md
└── CLAUDE.md
```

### 2. Install Dependencies
The application uses only Python standard library, so no additional installation is required.

### 3. Run the Application
```bash
cd hackathon-todo
python src/main.py
```

## Usage Instructions

### Main Menu Options
Once the application starts, you'll see the main menu with the following options:

1. **Add Task**: Create a new task with title, description, priority, category, due date, and recurrence
2. **View All Tasks**: Display all tasks with their details
3. **Update Task**: Modify an existing task by ID
4. **Delete Task**: Remove a task by ID (with confirmation)
5. **Toggle Task Completion**: Mark a task as complete/incomplete by ID
6. **Search / Filter Tasks**: Find tasks by keyword or filter by status/priority/category
7. **Sort Tasks**: Sort tasks by due date, priority, or title
8. **Exit**: Close the application

### Adding a Task
1. Select "Add Task" from the menu
2. Enter the required title
3. Optionally provide description, priority (High/Medium/Low), category, due date, and recurrence pattern
4. The task will be saved and assigned a unique ID

### Viewing Tasks
1. Select "View All Tasks" from the menu
2. All tasks will be displayed with ID, title, completion status, priority, category, and due date

### Managing Tasks
- To update or delete a task, you'll need its ID
- To toggle completion status, you'll need the task ID
- Confirmation will be required for delete operations

## Features

### Task Management
- Add, view, update, and delete tasks
- Mark tasks as complete/incomplete
- Set priorities (High, Medium, Low)
- Assign categories for organization

### Advanced Features
- Set due dates and receive reminders
- Create recurring tasks (Daily, Weekly, Monthly)
- Search and filter tasks
- Sort tasks by various criteria

### Data Persistence
- Tasks are automatically saved to `data/tasks.json`
- Tasks are loaded automatically when the application starts
- Data persists between application sessions

## Error Handling
- Invalid inputs are handled gracefully with user-friendly error messages
- The application will not crash on invalid user input
- Clear error messages help users understand what went wrong

## Testing
To run the tests:
```bash
python -m pytest tests/
```
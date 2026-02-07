# Internal API Contracts: Todo In-Memory Python Console App

## Overview
This document defines the internal interfaces and contracts for the components of the Todo console application.

## Task Service Interface

### Task Creation
- **Method**: `create_task(title, description=None, priority="Medium", category="", due_date=None, recurring="None")`
- **Input**: Task properties as specified in data model
- **Output**: Task object with assigned ID
- **Validation**: Title must not be empty, priority must be valid, recurring must be valid
- **Error Handling**: Raises ValueError for invalid inputs

### Task Retrieval
- **Method**: `get_all_tasks()`
- **Input**: None
- **Output**: List of all Task objects
- **Method**: `get_task_by_id(task_id)`
- **Input**: Integer task ID
- **Output**: Task object or None if not found

### Task Update
- **Method**: `update_task(task_id, **updates)`
- **Input**: Task ID and fields to update
- **Output**: Updated Task object or None if task not found
- **Validation**: Updates must conform to data model validation rules

### Task Deletion
- **Method**: `delete_task(task_id)`
- **Input**: Integer task ID
- **Output**: Boolean indicating success
- **Error Handling**: Returns False if task not found

### Task Completion Toggle
- **Method**: `toggle_completion(task_id)`
- **Input**: Integer task ID
- **Output**: Updated Task object or None if not found

### Task Search and Filter
- **Method**: `search_tasks(keyword)`
- **Input**: Search keyword string
- **Output**: List of Task objects matching keyword in title
- **Method**: `filter_tasks(completed=None, priority=None, category=None)`
- **Input**: Filter criteria (any combination)
- **Output**: List of Task objects matching criteria

### Task Sorting
- **Method**: `sort_tasks(sort_by="id", ascending=True)`
- **Input**: Sort criteria (id, due_date, priority, title)
- **Output**: List of Task objects sorted accordingly

## Storage Service Interface

### Data Persistence
- **Method**: `save_tasks(tasks)`
- **Input**: List of Task objects
- **Output**: Boolean indicating success
- **Error Handling**: Raises exception if save fails

- **Method**: `load_tasks()`
- **Input**: None
- **Output**: List of Task objects or empty list if no data
- **Error Handling**: Returns empty list if file doesn't exist or is corrupted

### File Management
- **Method**: `get_storage_path()`
- **Input**: None
- **Output**: String path to storage file
- **Method**: `backup_data()`
- **Input**: None
- **Output**: Boolean indicating success of backup

## Console Interface Contract

### Input Validation
- All user inputs must be validated before processing
- Invalid inputs should result in user-friendly error messages
- Menu navigation should be robust against invalid selections

### Output Formatting
- Task lists should be displayed in a clear, readable format
- Error messages should be descriptive and actionable
- Confirmation prompts should be clear about the action to be taken

## Error Handling Contract

### Validation Errors
- All validation errors must result in user-friendly messages
- Application must not crash on invalid input
- Invalid operations must be gracefully rejected with explanations

### System Errors
- File I/O errors should be caught and handled gracefully
- Unexpected errors should not crash the application
- When possible, provide fallback behavior for system errors
# Data Model: Todo In-Memory Python Console App

## Task Entity

### Fields
- **id** (integer, auto-increment)
  - Unique identifier for each task
  - Auto-generated when task is created
  - Primary key for task identification

- **title** (string, required)
  - The main description of the task
  - Cannot be empty (validation required)
  - User-defined text describing the task

- **description** (string, optional)
  - Additional details about the task
  - Can be empty or null
  - User-defined optional information

- **completed** (boolean, default false)
  - Status indicator for task completion
  - True if task is completed, False if pending
  - Default value is False when task is created

- **priority** (string, required, values: "High", "Medium", "Low")
  - Priority level of the task
  - Must be one of the three specified values
  - Default value if not specified: "Medium"

- **category** (string, optional)
  - Classification tag for the task
  - Free text field for user-defined categories
  - Can be empty or null

- **due_date** (datetime, optional)
  - Date and time when the task is due
  - Can be null if no due date is set
  - Used for sorting and reminder functionality

- **recurring** (string, optional, values: "None", "Daily", "Weekly", "Monthly")
  - Recurrence pattern for the task
  - Determines if and how the task repeats
  - Default value: "None" (not recurring)

### Validation Rules
1. **Title Required**: The title field cannot be empty or null
2. **Priority Validation**: Priority must be one of "High", "Medium", "Low"
3. **Recurring Validation**: Recurring value must be one of "None", "Daily", "Weekly", "Monthly"
4. **Date Validation**: If due_date is provided, it must be a valid datetime

### State Transitions
- **Creation**: When a task is created, `completed` is set to False, and `id` is auto-assigned
- **Completion**: When a task is marked complete, `completed` changes from False to True
- **Reversion**: When a task is marked incomplete, `completed` changes from True to False
- **Recurring Completion**: When a recurring task is completed, a new instance is created with updated due date based on recurrence pattern

## Data Relationships
- The Task entity is standalone with no direct relationships to other entities
- Tasks are stored in a collection/list structure in memory
- Persistence is achieved through JSON serialization of the task collection

## Storage Format
- In-memory representation: Python list of Task objects/dictionaries
- Persistent storage: JSON file containing array of task objects
- File format follows the structure defined in the Task entity fields
---
id: 2
title: Todo App Spec
stage: spec
date: 2026-01-02
surface: agent
model: Claude Sonnet 4.5
feature: todo-app
branch: 001-todo-app
user: user
command: /sp.specify
labels: ["specification", "todo-app", "console-app", "python"]
links:
  spec: specs/001-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-app/spec.md
 - specs/001-todo-app/checklists/requirements.md
 - history/prompts/todo-app/2-todo-app-spec.spec.prompt.md
tests: []
---

## Prompt

```text
Read this specification carefully and implement EVERYTHING exactly as written.

This is a SINGLE console-based Todo application.
All features are unified.
The menu must NOT mention Basic, Intermediate, or Advanced.

================================
PROJECT OVERVIEW
================================

Project Name: Todo In-Memory Python Console App
Language: Python
Interface: Console (Terminal)

================================
FEATURES (ALL INCLUDED TOGETHER)
================================

1. ADD TASK
- Required: Title
- Optional:
  - Description
  - Priority (High / Medium / Low)
  - Category / Tag (e.g., Work, Home, Study)
  - Due date & time
  - Recurring rule (None / Daily / Weekly / Monthly)

Title must not be empty.

--------------------------------

2. VIEW ALL TASKS
Each task must display:
- ID
- Title
- Completion status (✔ Completed / ❌ Pending)
- Priority
- Category
- Due date (if any)

If no tasks exist, show a friendly message.

--------------------------------

3. UPDATE TASK
- User selects task by ID
- Can update:
  - Title
  - Description
  - Priority
  - Category
  - Due date
  - Recurring rule

Invalid ID → show clear error.

--------------------------------

4. DELETE TASK
- Select task by ID
- Ask for confirmation (Yes / No)
- Delete only after confirmation.

--------------------------------

5. MARK TASK COMPLETE / INCOMPLETE
- Toggle completion status by ID
- Confirm change in output.

--------------------------------

6. PRIORITIES & CATEGORIES
- Priority values: High, Medium, Low
- Category: free text
- Defaults applied if skipped.

--------------------------------

7. SEARCH & FILTER
- Search by keyword in title
- Filter by:
  - Completion status
  - Priority
  - Category

--------------------------------

8. SORT TASKS
- Sort by:
  - Due date
  - Priority
  - Alphabetical order (title)
- Sorting does not modify data permanently.

--------------------------------

9. RECURRING TASKS
- Supported rules:
  - Daily
  - Weekly
  - Monthly
- When a recurring task is completed:
  - Automatically schedule the next occurrence.

--------------------------------

10. DUE DATES & REMINDERS
- Allow due date and time input
- Validate date & time
- Show console reminder messages when deadline is near
- Must not crash the app.

================================
DATA MODEL
================================

Each task must contain:

- id (integer, auto-increment)
- title (string, required)
- description (string, optional)
- completed (boolean, default false)
- priority (High / Medium / Low)
- category (string)
- due_date (datetime or null)
- recurring (None / Daily / Weekly / Monthly)

================================
STORAGE RULES
================================

- Tasks stored in memory
- Persist tasks using JSON file
- Auto-load on app start
- Auto-save after every change

================================
UNIFIED MENU (ONLY ONE MENU)
================================

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Search / Filter Tasks
7. Sort Tasks
8. Exit

Do NOT mention levels in menu.

================================
PROJECT STRUCTURE (MANDATORY)
================================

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
├── README.md
└── CLAUDE.md

================================
ERROR HANDLING
================================

- Invalid menu input → error + re-display menu
- Invalid task ID → friendly message
- App must NEVER crash

================================
FINAL RULES
================================

- Implement all features together
- Do not add extra features
- Follow Constitution strictly
- Application must run successfully in terminal

END OF SPECIFICATION
```

## Response snapshot

# Feature Specification: Todo In-Memory Python Console App

**Feature Branch**: `001-todo-app`
**Created**: 2026-01-02
**Status**: Draft
**Input**: User description: "Read this specification carefully and implement EVERYTHING exactly as written.

This is a SINGLE console-based Todo application.
All features are unified.
The menu must NOT mention Basic, Intermediate, or Advanced.

================================
PROJECT OVERVIEW
================================

Project Name: Todo In-Memory Python Console App
Language: Python
Interface: Console (Terminal)

================================
FEATURES (ALL INCLUDED TOGETHER)
================================

1. ADD TASK
- Required: Title
- Optional:
  - Description
  - Priority (High / Medium / Low)
  - Category / Tag (e.g., Work, Home, Study)
  - Due date & time
  - Recurring rule (None / Daily / Weekly / Monthly)

Title must not be empty.

--------------------------------

2. VIEW ALL TASKS
Each task must display:
- ID
- Title
- Completion status (✔ Completed / ❌ Pending)
- Priority
- Category
- Due date (if any)

If no tasks exist, show a friendly message.

--------------------------------

3. UPDATE TASK
- User selects task by ID
- Can update:
  - Title
  - Description
  - Priority
  - Category
  - Due date
  - Recurring rule

Invalid ID → show clear error.

--------------------------------

4. DELETE TASK
- Select task by ID
- Ask for confirmation (Yes / No)
- Delete only after confirmation.

--------------------------------

5. MARK TASK COMPLETE / INCOMPLETE
- Toggle completion status by ID
- Confirm change in output.

--------------------------------

6. PRIORITIES & CATEGORIES
- Priority values: High, Medium, Low
- Category: free text
- Defaults applied if skipped.

--------------------------------

7. SEARCH & FILTER
- Search by keyword in title
- Filter by:
  - Completion status
  - Priority
  - Category

--------------------------------

8. SORT TASKS
- Sort by:
  - Due date
  - Priority
  - Alphabetical order (title)
- Sorting does not modify data permanently.

--------------------------------

9. RECURRING TASKS
- Supported rules:
  - Daily
  - Weekly
  - Monthly
- When a recurring task is completed:
  - Automatically schedule the next occurrence.

--------------------------------

10. DUE DATES & REMINDERS
- Allow due date and time input
- Validate date & time
- Show console reminder messages when deadline is near
- Must not crash the app.

================================
DATA MODEL
================================

Each task must contain:

- id (integer, auto-increment)
- title (string, required)
- description (string, optional)
- completed (boolean, default false)
- priority (High / Medium / Low)
- category (string)
- due_date (datetime or null)
- recurring (None / Daily / Weekly / Monthly)

================================
STORAGE RULES
================================

- Tasks stored in memory
- Persist tasks using JSON file
- Auto-load on app start
- Auto-save after every change

================================
UNIFIED MENU (ONLY ONE MENU)
================================

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Search / Filter Tasks
7. Sort Tasks
8. Exit

Do NOT mention levels in menu.

================================
PROJECT STRUCTURE (MANDATORY)
================================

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
├── README.md
└── CLAUDE.md

================================
ERROR HANDLING
================================

- Invalid menu input → error + re-display menu
- Invalid task ID → friendly message
- App must NEVER crash

================================
FINAL RULES
================================

- Implement all features together
- Do not add extra features
- Follow Constitution strictly
- Application must run successfully in terminal

END OF SPECIFICATION"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add and View Tasks (Priority: P1)

The user needs to be able to add new tasks to their todo list and view all existing tasks to keep track of what they need to do.

**Why this priority**: This is the core functionality of a todo app - users must be able to add tasks and see them to have any value from the application.

**Independent Test**: Can be fully tested by adding several tasks with different properties and then viewing the list to confirm all tasks appear as expected.

**Acceptance Scenarios**:
1. **Given** the user is at the main menu, **When** they select "Add Task", **Then** they can enter task details (title, description, priority, category, due date, recurring rule) and the task is saved to the list
2. **Given** the user has added one or more tasks, **When** they select "View All Tasks", **Then** they see a list of all tasks with ID, title, completion status, priority, category, and due date (if any)

---

### User Story 2 - Update and Delete Tasks (Priority: P2)

The user needs to modify or remove existing tasks when their requirements change or when tasks are no longer needed.

**Why this priority**: After basic creation and viewing, users need to manage their tasks by updating details or removing tasks that are no longer relevant.

**Independent Test**: Can be tested by adding a task, updating its properties, and verifying the changes persist; similarly, deleting a task and confirming it no longer appears in the list.

**Acceptance Scenarios**:
1. **Given** the user has existing tasks, **When** they select "Update Task" and provide a valid task ID, **Then** they can modify the task's title, description, priority, category, due date, or recurring rule
2. **Given** the user has existing tasks, **When** they select "Delete Task" and confirm deletion after providing a valid task ID, **Then** the task is permanently removed from the list

---

### User Story 3 - Mark Tasks Complete and Manage Status (Priority: P3)

The user needs to track their progress by marking tasks as complete and toggling their status as needed.

**Why this priority**: Task completion is a core part of task management - users need to mark tasks as done and potentially revert completed tasks back to pending.

**Independent Test**: Can be tested by adding a task, marking it complete, confirming the status changes, and optionally toggling it back to incomplete.

**Acceptance Scenarios**:
1. **Given** the user has existing tasks, **When** they select "Toggle Task Completion" and provide a valid task ID, **Then** the task's completion status is switched (completed becomes pending, pending becomes completed)
2. **Given** a task is marked as completed, **When** viewing the task list, **Then** the task shows a completed status indicator (✔) instead of pending (❌)

---

### Edge Cases

- What happens when the user enters an invalid task ID for update/delete operations?
- How does the system handle empty or invalid input when adding tasks (especially required title field)?
- What happens when the user enters an invalid menu option?
- How does the system handle invalid date/time formats for due dates?
- What happens when the user tries to update/delete a task that doesn't exist?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to add tasks with a required title and optional description, priority (High/Medium/Low), category, due date/time, and recurring rule (None/Daily/Weekly/Monthly)
- **FR-002**: System MUST display all tasks with ID, title, completion status (✔ Completed/❌ Pending), priority, category, and due date (if any)
- **FR-003**: Users MUST be able to update existing tasks by ID, modifying title, description, priority, category, due date, or recurring rule
- **FR-004**: Users MUST be able to delete tasks by ID with confirmation to prevent accidental deletion
- **FR-005**: Users MUST be able to toggle task completion status by ID
- **FR-006**: System MUST validate that task title is not empty when adding tasks
- **FR-007**: System MUST support search functionality to find tasks by keyword in title
- **FR-008**: System MUST support filtering tasks by completion status, priority, and category
- **FR-009**: System MUST support sorting tasks by due date, priority, and alphabetical order (title)
- **FR-010**: System MUST handle recurring tasks with supported rules: None, Daily, Weekly, Monthly
- **FR-011**: System MUST automatically schedule the next occurrence of a recurring task when it's marked complete
- **FR-012**: System MUST validate date and time input for due dates
- **FR-013**: System MUST show console reminder messages when deadlines are near
- **FR-014**: System MUST store tasks in memory and persist them using JSON file storage
- **FR-015**: System MUST auto-load tasks on app start and auto-save after every change
- **FR-016**: System MUST provide a unified menu with options: Add Task, View All Tasks, Update Task, Delete Task, Toggle Task Completion, Search/Filter Tasks, Sort Tasks, Exit
- **FR-017**: System MUST handle invalid menu input with error messages and re-display the menu
- **FR-018**: System MUST handle invalid task ID with clear error messages
- **FR-019**: System MUST never crash on invalid input or other errors

### Key Entities

- **Task**: The core entity representing a user's todo item with properties including ID (integer, auto-increment), title (string, required), description (string, optional), completion status (boolean, default false), priority (High/Medium/Low), category (string), due date (datetime or null), and recurring rule (None/Daily/Weekly/Monthly)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task in under 30 seconds with all optional fields completed
- **SC-002**: Users can view all tasks and see a clear display of task information within 2 seconds of selecting the option
- **SC-003**: Users can successfully update task properties by ID with confirmation of changes in under 15 seconds
- **SC-004**: Users can delete tasks with confirmation and see the task removed from the list in under 10 seconds
- **SC-005**: Users can toggle task completion status and see the change reflected immediately in the task list
- **SC-006**: Users can search for tasks by keyword and receive results within 2 seconds
- **SC-007**: Users can filter tasks by completion status, priority, or category and see filtered results within 2 seconds
- **SC-008**: Users can sort tasks by due date, priority, or title and see sorted results within 2 seconds
- **SC-009**: System maintains 100% uptime during user sessions with no crashes on invalid input
- **SC-010**: All task data persists correctly between application sessions with 99%+ accuracy

## Outcome

- ✅ Impact: Complete feature specification created for todo app with all required functionality
- 🧪 Tests: No tests required for specification creation
- 📁 Files: Created spec file at specs/001-todo-app/spec.md and checklist at specs/001-todo-app/checklists/requirements.md
- 🔁 Next prompts: Ready for /sp.plan or /sp.clarify to continue development
- 🧠 Reflection: Specification follows all constitution requirements and includes comprehensive user stories, requirements, and success criteria

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - Specification successfully created and validated
- Prompt variant (if applicable): Feature specification creation
- Next experiment (smallest change to try): Proceed with planning phase based on this specification
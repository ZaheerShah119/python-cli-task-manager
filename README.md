# Python CLI Task Manager

A Python-based command-line application designed to help users organize daily tasks, manage task progress, and generate meaningful summary reports.

## Project Overview

The **Python CLI Task Manager** is a practical project developed using core Python programming concepts.

It consists of two independent programs:

1. `task_manager.py` – Manages daily tasks through an interactive menu.
2. `task_summary_analyzer.py` – Collects task information and generates a detailed progress report.

Both programs run independently and require Python 3.11 or later.

## Project Structure

```text
python-cli-task-manager/
│
├── task_manager.py
├── task_summary_analyzer.py
└── README.md
```

## Program 1: CLI Task Manager

File: `task_manager.py`

This program provides an interactive menu for managing daily tasks.

### Features

- Add new tasks with a title and description.
- Assign unique IDs to tasks.
- Select categories: Study, Work, Personal, and Health.
- Set initial task status to Pending.
- Display all available tasks.
- Search tasks by ID or title.
- Update task status to Pending or Completed.
- Delete tasks with confirmation.
- Filter tasks by category.
- Display total, pending, and completed task counts.
- Validate user input and handle invalid menu selections.

## Program 2: Task Summary and Progress Analyzer

File: `task_summary_analyzer.py`

This independent program collects task information and generates a progress report.

### Features

- Accept the number of tasks to analyze.
- Collect task titles, categories, and statuses.
- Validate empty task titles.
- Validate category and status selections.
- Store information using lists and dictionaries.
- Calculate total, pending, and completed tasks.
- Generate category-wise task counts.
- Calculate task completion percentage.
- Display separate lists of pending and completed tasks.
- Handle zero tasks and invalid inputs.

## Python Concepts Used

| Concept | Application |
|---|---|
| Variables and Data Types | Store task information and calculations |
| Input and Output | `input()` and `print()` |
| Conditional Statements | `if`, `elif`, and `else` |
| Loops | `for` and `while` |
| Functions | Reusable program operations |
| Parameters and Return Values | Pass and return task information |
| Local and Global Scope | Manage application data |
| String Methods | `.strip()`, `.casefold()` |
| Lists | Store and manage task collections |
| List Methods | `.append()`, `.remove()` |
| Tuples | Define fixed categories and statuses |
| Dictionaries | Store individual task records |
| Searching and Filtering | Find tasks by ID, title, or status |
| Input Validation | Reject invalid entries |
| Exception Handling | Handle invalid numeric input |
| F-Strings | Format output and reports |

## Installation and Execution

### Requirements

- Python 3.11 or later
- Windows, Linux, or macOS
- Command Prompt or Terminal
- Visual Studio Code (optional)

No external Python libraries are required.

### Step 1: Clone the Repository

```bash
git clone https://github.com/ZaheerShah119/python-cli-task-manager.git
```

### Step 2: Open the Project Directory

```bash
cd python-cli-task-manager
```

### Step 3: Run Program 1

```bash
python task_manager.py
```

### Step 4: Run Program 2

Open another terminal or finish the first program, then execute:

```bash
python task_summary_analyzer.py
```

**Note:** Both programs are independent and must be executed separately.

## Sample Input and Output

### Program 1: CLI Task Manager

**Sample Input**

```text
Enter your choice (1-8): 1

Enter task title: Python Assignment

Enter task description: Complete Python project

Select category number: 1
```

**Sample Output**

```text
Task added successfully!

Your new Task ID is: 1
Initial status: Pending
```

**Task Statistics**

```text
Total Tasks     : 1
Pending Tasks   : 1
Completed Tasks : 0
```

### Program 2: Task Summary and Progress Analyzer

**Sample Input**

| Task Title | Category | Status |
|---|---|---|
| Python Assignment | Study | Completed |
| Prepare Presentation | Study | Pending |
| Daily Exercise | Health | Completed |

**Sample Output**

```text
TASK SUMMARY AND PROGRESS REPORT

GENERAL TASK STATISTICS
--------------------------------
Total Tasks          : 3
Completed Tasks      : 2
Pending Tasks        : 1
Completion Percentage: 66.67%

CATEGORY-WISE TASK SUMMARY
--------------------------------
Study          : 2
Work           : 0
Personal       : 0
Health         : 1
```

## Unit Test Cases and Test Results

The following test scenarios cover valid, invalid, and boundary conditions for both programs.

### Program 1: task_manager.py

| ID | Test Scenario | Expected Result |
|---|---|---|
| P1-01 | Add a valid task | Task created successfully |
| P1-02 | Enter empty task title | Empty title rejected |
| P1-03 | Enter empty description | Empty description rejected |
| P1-04 | Select invalid category | Invalid selection rejected |
| P1-05 | Display tasks when list is empty | Appropriate message displayed |
| P1-06 | Search existing task by ID | Matching task displayed |
| P1-07 | Search non-existing task | Task not found message |
| P1-08 | Update task status | Status updated successfully |
| P1-09 | Enter invalid task ID | Error message displayed |
| P1-10 | Delete existing task | Confirmation and deletion |
| P1-11 | Delete non-existing task | Appropriate error message |
| P1-12 | Filter tasks by category | Only matching tasks displayed |
| P1-13 | Count pending and completed tasks | Correct statistics displayed |
| P1-14 | Enter invalid menu option | Application continues safely |
| P1-15 | Select Exit | Application terminates safely |

### Program 2: task_summary_analyzer.py

| ID | Test Scenario | Expected Result |
|---|---|---|
| P2-01 | Enter multiple valid tasks | All tasks collected |
| P2-02 | Enter zero tasks | Empty report generated |
| P2-03 | Enter negative task count | Input rejected |
| P2-04 | Enter non-numeric task count | Validation message displayed |
| P2-05 | Enter empty task title | Empty title rejected |
| P2-06 | Select invalid category | Invalid selection rejected |
| P2-07 | Select invalid status | Invalid selection rejected |
| P2-08 | All tasks completed | Completion percentage 100% |
| P2-09 | All tasks pending | Completion percentage 0% |
| P2-10 | Mix completed and pending tasks | Correct percentage calculated |
| P2-11 | Multiple tasks in same category | Correct category count |
| P2-12 | No pending tasks | Appropriate empty pending list |
| P2-13 | No completed tasks | Appropriate empty completed list |
| P2-14 | All four categories represented | Correct count for each category |
| P2-15 | Zero-task percentage calculation | 0.00%, no division error |

### Test Execution Record

Update this table after executing the corresponding scenarios.

| Program | Total Test Cases | Execution Status |
|---|---:|---|
| Program 1 | 15 | Record actual results |
| Program 2 | 15 | Record actual results |
| **Total** | **30** | **Pending final verification** |

**Testing Policy:** A test case should only be marked PASS after its actual execution produces the expected result. Record FAIL for unexpected results and fix the issue before submission.

## Data Storage

Both programs use Python's in-memory data structures.

- Program 1 maintains its own task list while running.
- Program 2 collects its own task information independently.

Task information is not permanently stored after the programs terminate. Persistent database storage is not part of the assignment requirements.

## Author Details

| Field | Information |
|---|---|
| GitHub Username | ZaheerShah119 |
| Repository Name | python-cli-task-manager |
| Repository URL | https://github.com/ZaheerShah119/python-cli-task-manager |
| Email | syedzaheershah2026@gmail.com |

## Learning Outcomes

Through this project, the following skills are demonstrated:

- Developing interactive command-line applications.
- Designing reusable Python functions.
- Managing data using lists, tuples, and dictionaries.
- Implementing conditional logic and loops.
- Applying input validation and exception handling.
- Searching and filtering collections.
- Generating task statistics and progress reports.
- Organizing programming projects using GitHub.

## Conclusion

The Python CLI Task Manager demonstrates the practical application of Python programming concepts through two independent programs. It provides task management functionality and a separate task progress analyzer, following the specified project requirements.
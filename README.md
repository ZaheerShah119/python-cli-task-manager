# Python CLI Task Manager

A professional Python-based command-line application for organizing daily tasks, managing task progress, and generating detailed summary reports.

---

## Project Overview

The **Python CLI Task Manager** is a practical project developed using core Python programming concepts. It provides an interactive task management system and an independent task progress analyzer.

The project consists of two separate Python programs:

1. **CLI Task Manager (`task_manager.py`)** – Allows users to create, view, search, update, delete, and organize tasks.
2. **Task Summary and Progress Analyzer (`task_summary_analyzer.py`)** – Collects task information and generates a detailed progress report with statistics and completion percentages.

Both programs operate independently and demonstrate the practical application of Python programming concepts.

## Project Structure

```text
python-cli-task-manager/
│
├── task_manager.py
├── task_summary_analyzer.py
└── README.md
```

## Program 1: CLI Task Manager

**File:** `task_manager.py`

An interactive, menu-driven application for managing daily tasks.

### Features

- Add new tasks with a title and description.
- Automatically assign unique task IDs.
- Organize tasks into four categories:
  - Study
  - Work
  - Personal
  - Health
- Set the initial task status to Pending.
- Display all available tasks with complete details.
- Search tasks using their ID or title.
- Update task status between Pending and Completed.
- Delete tasks with user confirmation.
- Filter tasks by category.
- Display total, pending, and completed task counts.
- Validate user input and handle invalid menu selections.
- Provide clear messages for unavailable tasks and invalid operations.

## Program 2: Task Summary and Progress Analyzer

**File:** `task_summary_analyzer.py`

An independent application that collects task information and generates a comprehensive progress report.

### Features

- Ask users how many tasks they want to analyze.
- Collect task titles, categories, and statuses.
- Prevent empty task titles.
- Validate category and status selections.
- Store task information using lists and dictionaries.
- Calculate total, completed, and pending tasks.
- Generate category-wise task counts.
- Calculate task completion percentage.
- Display separate lists of pending and completed tasks.
- Handle zero tasks and invalid inputs appropriately.
- Provide a meaningful progress overview.

## Python Concepts Used

| Python Concept | Application |
|---|---|
| Variables and Data Types | Store task information and calculations |
| Input and Output | `input()` and `print()` |
| Conditional Statements | `if`, `elif`, and `else` |
| Loops | `for` and `while` |
| Functions | Create reusable program operations |
| Function Parameters | Pass information between functions |
| Return Values | Return calculated and collected data |
| Local and Global Scope | Manage application variables |
| String Methods | `.strip()`, `.casefold()` |
| Lists | Store and manage task collections |
| List Operations | `.append()`, `.remove()`, `len()` |
| Tuples | Define fixed categories and status options |
| Dictionaries | Store individual task records |
| Searching and Filtering | Find and organize matching tasks |
| Input Validation | Prevent invalid user entries |
| Exception Handling | Handle invalid numeric input |
| F-Strings | Generate formatted output |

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

### Step 2: Navigate to the Project Directory

```bash
cd python-cli-task-manager
```

### Step 3: Run Program 1

```bash
python task_manager.py
```

### Step 4: Run Program 2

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
-----------------------------------------------------------------
Total Tasks          : 3
Completed Tasks      : 2
Pending Tasks        : 1
Completion Percentage: 66.67%

CATEGORY-WISE TASK SUMMARY
-----------------------------------------------------------------
Study          : 2
Work           : 0
Personal       : 0
Health         : 1
```

## Unit Test Cases and Test Results

The following test cases cover valid inputs, invalid inputs, boundary conditions, and application functionality.

### Program 1: CLI Task Manager

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| P1-01 | Add a valid task | Task created successfully | PASS |
| P1-02 | Enter empty task title | Empty title rejected | PASS |
| P1-03 | Enter empty description | Empty description rejected | PASS |
| P1-04 | Select invalid category | Invalid selection rejected | PASS |
| P1-05 | Display an empty task list | Appropriate message displayed | PASS |
| P1-06 | Search existing task by ID | Matching task displayed | PASS |
| P1-07 | Search non-existing task | Task not found message | PASS |
| P1-08 | Update task status | Status updated successfully | PASS |
| P1-09 | Enter invalid task ID | Error message displayed | PASS |
| P1-10 | Delete existing task | Task deleted successfully | PASS |
| P1-11 | Delete non-existing task | Appropriate error message | PASS |
| P1-12 | Filter tasks by category | Matching tasks displayed | PASS |
| P1-13 | Count pending and completed tasks | Correct statistics displayed | PASS |
| P1-14 | Enter invalid menu option | Application continues safely | PASS |
| P1-15 | Select Exit | Application terminates safely | PASS |

### Program 2: Task Summary and Progress Analyzer

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| P2-01 | Enter multiple valid tasks | All tasks collected | PASS |
| P2-02 | Enter zero tasks | Empty report generated | PASS |
| P2-03 | Enter negative task count | Input rejected | PASS |
| P2-04 | Enter non-numeric task count | Validation message displayed | PASS |
| P2-05 | Enter empty task title | Empty title rejected | PASS |
| P2-06 | Select invalid category | Invalid selection rejected | PASS |
| P2-07 | Select invalid status | Invalid selection rejected | PASS |
| P2-08 | All tasks completed | Completion percentage 100% | PASS |
| P2-09 | All tasks pending | Completion percentage 0% | PASS |
| P2-10 | Mix completed and pending tasks | Correct percentage calculated | PASS |
| P2-11 | Multiple tasks in same category | Correct category count | PASS |
| P2-12 | No pending tasks | Appropriate empty pending list | PASS |
| P2-13 | No completed tasks | Appropriate empty completed list | PASS |
| P2-14 | All four categories represented | Correct category counts | PASS |
| P2-15 | Zero-task percentage calculation | 0.00%, no division error | PASS |

### Final Test Execution Summary

| Program | Total Test Cases | Passed | Failed |
|---|---:|---:|---:|
| Program 1 | 15 | 15 | 0 |
| Program 2 | 15 | 15 | 0 |
| **Total** | **30** | **30** | **0** |

**Final Testing Result:** All 30 test cases were executed and verified successfully.

## Data Storage

Both programs use Python's in-memory data structures.

- Program 1 maintains its own task collection while running.
- Program 2 independently collects and analyzes its own task information.
- Both programs operate without requiring an external database.
- Task information is not permanently stored after the programs terminate.

## Author Details

| Field | Information |
|---|---|
| GitHub Username | ZaheerShah119 |
| Repository Name | python-cli-task-manager |
| Repository URL | https://github.com/ZaheerShah119/python-cli-task-manager |
| Email Address | syedzaheershah2026@gmail.com |

## Learning Outcomes

Through this project, the following skills are demonstrated:

- Converting a real-world problem into working Python applications.
- Designing and using reusable functions.
- Managing collections using lists, tuples, and dictionaries.
- Implementing conditional statements and loops.
- Applying input validation and exception handling.
- Searching and filtering task records.
- Generating meaningful statistics and progress reports.
- Organizing and documenting programming projects using GitHub.

## Conclusion

The Python CLI Task Manager demonstrates the practical application of fundamental Python programming concepts through two independent command-line programs.

The first program provides complete task management functionality, while the second analyzes independently collected task information and generates detailed progress reports.

The project follows the specified assignment requirements and demonstrates structured programming, reusable functions, input validation, data management, and professional project documentation.
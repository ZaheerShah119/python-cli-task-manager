
"""
Project: CLI Task Manager
Program 2: Task Summary and Progress Analyzer

Description:
This independent program collects task information and
generates a detailed summary and progress report.
"""

# Fixed categories and available task statuses
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def display_header(title):
    """Display a formatted application heading."""
    print("\n" + "=" * 65)
    print(title.center(65))
    print("=" * 65)


def get_valid_task_count():
    """Get a valid non-negative number of tasks."""
    while True:
        try:
            task_count = int(
                input("How many tasks do you want to analyze? ").strip()
            )

            if task_count < 0:
                print("Error: Number of tasks cannot be negative.")
                continue

            return task_count

        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_valid_title():
    """Collect a task title and prevent empty input."""
    while True:
        title = input("Enter task title: ").strip()

        if title:
            return title

        print("Error: Task title cannot be empty.")


def get_valid_selection(options, field_name):
    """Display options and validate the user's selection."""
    while True:
        print(f"\nSelect {field_name}:")

        for index, option in enumerate(options, start=1):
            print(f"{index}. {option}")

        choice = input("Enter your choice: ").strip()

        if choice.isdigit():
            choice_number = int(choice)

            if 1 <= choice_number <= len(options):
                return options[choice_number - 1]

        print(
            f"Invalid {field_name}. "
            "Please select a valid option number."
        )


def collect_tasks():
    """
    Collect task titles, categories, and statuses.
    Store task information in a list of dictionaries.
    """
    display_header("TASK INFORMATION COLLECTION")

    total_tasks = get_valid_task_count()
    task_list = []

    if total_tasks == 0:
        print("\nNo tasks entered. An empty report will be generated.")
        return task_list

    for task_number in range(1, total_tasks + 1):
        print(f"\nTASK {task_number} OF {total_tasks}")
        print("-" * 65)

        title = get_valid_title()

        category = get_valid_selection(
            CATEGORIES, "task category"
        )

        status = get_valid_selection(
            STATUSES, "task status"
        )

        task = {
            "title": title,
            "category": category,
            "status": status
        }

        task_list.append(task)

        print("\nTask recorded successfully!")

    return task_list


def calculate_percentage(completed, total):
    """Calculate completion percentage without division by zero."""
    if total == 0:
        return 0.0

    return (completed / total) * 100


def count_tasks_by_category(task_list):
    """Count the number of tasks in each predefined category."""
    category_counts = {
        category: 0 for category in CATEGORIES
    }

    for task in task_list:
        category_counts[task["category"]] += 1

    return category_counts


def filter_tasks_by_status(task_list, status):
    """Return tasks matching the requested status."""
    return [
        task for task in task_list
        if task["status"] == status
    ]


def display_task_list(title, task_list):
    """Display tasks belonging to a particular status."""
    print(f"\n{title}")
    print("-" * 65)

    if not task_list:
        print("No tasks available.")
        return

    for number, task in enumerate(task_list, start=1):
        print(
            f"{number}. {task['title']} "
            f"| Category: {task['category']}"
        )


def generate_summary_report(task_list):
    """Calculate and display the complete progress report."""
    display_header("TASK SUMMARY AND PROGRESS REPORT")

    total_tasks = len(task_list)

    completed_tasks = filter_tasks_by_status(
        task_list, "Completed"
    )

    pending_tasks = filter_tasks_by_status(
        task_list, "Pending"
    )

    completed_count = len(completed_tasks)
    pending_count = len(pending_tasks)

    completion_percentage = calculate_percentage(
        completed_count, total_tasks
    )

    category_counts = count_tasks_by_category(task_list)

    # General statistics
    print("\n1. GENERAL TASK STATISTICS")
    print("-" * 65)
    print(f"Total Tasks          : {total_tasks}")
    print(f"Completed Tasks      : {completed_count}")
    print(f"Pending Tasks        : {pending_count}")
    print(f"Completion Percentage: {completion_percentage:.2f}%")

    # Category statistics
    print("\n2. CATEGORY-WISE TASK SUMMARY")
    print("-" * 65)

    for category, count in category_counts.items():
        print(f"{category:<15}: {count}")

    # Progress overview
    print("\n3. TASK PROGRESS OVERVIEW")
    print("-" * 65)

    if total_tasks == 0:
        print("No tasks available for progress analysis.")
    elif completed_count == total_tasks:
        print("All tasks completed successfully!")
    elif pending_count == total_tasks:
        print("All tasks are pending.")
    else:
        print("Tasks are partially completed.")

    # Pending tasks
    display_task_list("4. PENDING TASKS", pending_tasks)

    # Completed tasks
    display_task_list("5. COMPLETED TASKS", completed_tasks)

    display_header("END OF SUMMARY REPORT")


def main():
    """Main function to execute the analyzer independently."""
    display_header("CLI TASK SUMMARY AND PROGRESS ANALYZER")

    task_list = collect_tasks()

    generate_summary_report(task_list)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram terminated safely.")

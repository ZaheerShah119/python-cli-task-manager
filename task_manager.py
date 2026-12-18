
"""
Project: CLI Task Manager
File: task_manager.py

A menu-driven application for creating, viewing, searching,
updating, deleting, and organizing daily tasks.
"""

# Fixed categories and status options
CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")

# Application data
tasks = []
next_task_id = 1


def display_header(title):
    """Display a consistent application heading."""
    print("\n" + "=" * 65)
    print(f"{title:^65}")
    print("=" * 65)


def get_non_empty_input(prompt):
    """Get input that cannot be empty."""
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Error: This field cannot be empty. Please try again.")


def select_option(options, prompt):
    """Display and validate a selection from fixed options."""
    while True:
        print("\nAvailable options:")

        for index, option in enumerate(options, start=1):
            print(f"{index}. {option}")

        choice = input(prompt).strip()

        if choice.isdigit():
            choice_number = int(choice)

            if 1 <= choice_number <= len(options):
                return options[choice_number - 1]

        print("Invalid selection. Please enter a valid option number.")


def find_task_by_id(task_id):
    """Return a task matching the given ID, or None."""
    for task in tasks:
        if task["id"] == task_id:
            return task

    return None


def display_task(task):
    """Display complete details of one task."""
    print("-" * 65)
    print(f"Task ID     : {task['id']}")
    print(f"Title       : {task['title']}")
    print(f"Description : {task['description']}")
    print(f"Category    : {task['category']}")
    print(f"Status      : {task['status']}")
    print("-" * 65)


def add_task():
    """Create a new task with a unique ID."""
    global next_task_id

    display_header("ADD A NEW TASK")

    title = get_non_empty_input("Enter task title: ")
    description = get_non_empty_input("Enter task description: ")
    category = select_option(CATEGORIES, "Select category number: ")

    new_task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending"
    }

    tasks.append(new_task)

    print("\nTask added successfully!")
    print(f"Your new Task ID is: {next_task_id}")
    print("Initial status: Pending")

    next_task_id += 1


def display_all_tasks():
    """Display every available task."""
    display_header("ALL TASKS")

    if not tasks:
        print("No tasks available. Please add a task first.")
        return

    print(f"Total tasks: {len(tasks)}")

    for task in tasks:
        display_task(task)


def search_task():
    """Search for a task using its ID or title."""
    display_header("SEARCH FOR A TASK")

    if not tasks:
        print("No tasks available to search.")
        return

    query = get_non_empty_input(
        "Enter Task ID or task title to search: "
    )

    matching_tasks = []

    if query.isdigit():
        task = find_task_by_id(int(query))

        if task:
            matching_tasks.append(task)
    else:
        matching_tasks = [
            task for task in tasks
            if query.casefold() in task["title"].casefold()
        ]

    if matching_tasks:
        print(f"\nFound {len(matching_tasks)} matching task(s):")

        for task in matching_tasks:
            display_task(task)
    else:
        print("\nTask not found. Please check your ID or title.")


def update_task_status():
    """Update the status of an existing task."""
    display_header("UPDATE TASK STATUS")

    if not tasks:
        print("No tasks available to update.")
        return

    task_id_input = input("Enter Task ID: ").strip()

    if not task_id_input.isdigit():
        print("Invalid Task ID. Please enter a positive integer.")
        return

    task = find_task_by_id(int(task_id_input))

    if task is None:
        print("Task not found. Invalid or unavailable Task ID.")
        return

    print(f"\nSelected task: {task['title']}")
    print(f"Current status: {task['status']}")

    new_status = select_option(
        STATUSES,
        "Select new status number: "
    )

    task["status"] = new_status

    print("\nTask status updated successfully!")
    print(f"New status: {task['status']}")


def delete_task():
    """Delete a task after user confirmation."""
    display_header("DELETE A TASK")

    if not tasks:
        print("No tasks available to delete.")
        return

    task_id_input = input("Enter Task ID to delete: ").strip()

    if not task_id_input.isdigit():
        print("Invalid Task ID. Please enter a positive integer.")
        return

    task = find_task_by_id(int(task_id_input))

    if task is None:
        print("Task not found. Invalid or unavailable Task ID.")
        return

    print("\nTask selected for deletion:")
    display_task(task)

    confirmation = input(
        "Are you sure you want to delete this task? (Y/N): "
    ).strip().casefold()

    if confirmation == "y":
        tasks.remove(task)
        print(f"\nTask ID {task['id']} deleted successfully!")
    elif confirmation == "n":
        print("Deletion cancelled.")
    else:
        print("Invalid confirmation. Task was not deleted.")


def display_tasks_by_category():
    """Display tasks belonging to a selected category."""
    display_header("TASKS BY CATEGORY")

    category = select_option(
        CATEGORIES,
        "Select category number: "
    )

    category_tasks = [
        task for task in tasks
        if task["category"] == category
    ]

    print(f"\nCategory: {category}")
    print(f"Tasks found: {len(category_tasks)}")

    if not category_tasks:
        print("No tasks found in this category.")
        return

    for task in category_tasks:
        display_task(task)


def count_tasks():
    """Display total, pending, and completed task counts."""
    display_header("TASK STATISTICS")

    total_tasks = len(tasks)

    pending_count = sum(
        1 for task in tasks
        if task["status"] == "Pending"
    )

    completed_count = sum(
        1 for task in tasks
        if task["status"] == "Completed"
    )

    print(f"Total Tasks     : {total_tasks}")
    print(f"Pending Tasks   : {pending_count}")
    print(f"Completed Tasks : {completed_count}")

    print("=" * 65)


def display_menu():
    """Display all application operations."""
    display_header("CLI TASK MANAGER")

    print("1. Add a New Task")
    print("2. Display All Tasks")
    print("3. Search for a Task")
    print("4. Update Task Status")
    print("5. Delete a Task")
    print("6. Display Tasks by Category")
    print("7. Count Tasks")
    print("8. Exit")

    print("=" * 65)


def main():
    """Run the main application loop."""
    display_header("WELCOME TO CLI TASK MANAGER")

    while True:
        display_menu()

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            display_all_tasks()

        elif choice == "3":
            search_task()

        elif choice == "4":
            update_task_status()

        elif choice == "5":
            delete_task()

        elif choice == "6":
            display_tasks_by_category()

        elif choice == "7":
            count_tasks()

        elif choice == "8":
            display_header("THANK YOU")
            print("Thank you for using CLI Task Manager!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid menu choice. Please select a number from 1 to 8.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nApplication closed safely. Goodbye!")

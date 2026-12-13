from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)


def add_task(tasks, title, description, due_date):
    valid, message = validate_task_title(title)
    if not valid:
        print(message)
        return

    valid, message = validate_task_description(description)
    if not valid:
        print(message)
        return

    valid, message = validate_due_date(due_date)
    if not valid:
        print(message)
        return

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(tasks, task_number):
    if not tasks:
        print("No tasks available.")
        return

    if not isinstance(task_number, int) or task_number < 1 or task_number > len(tasks):
        print("Invalid task number.")
        return

    tasks[task_number - 1]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks):
    found = False

    for index, task in enumerate(tasks, start=1):
        if not task["completed"]:
            if not found:
                print("\nPending Tasks:")
                found = True

            print(f"{index}. {task['title']}")
            print(f"   Description: {task['description']}")
            print(f"   Due date: {task['due_date']}")

    if not found:
        print("No pending tasks.")


def calculate_progress(tasks):
    total_tasks = len(tasks)

    if total_tasks == 0:
        print("No tasks available.")
        return

    completed_tasks = sum(1 for task in tasks if task["completed"])
    progress = (completed_tasks / total_tasks) * 100

    print(f"Progress: {progress:.2f}%")
    print(f"Completed: {completed_tasks}/{total_tasks}")

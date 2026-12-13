from datetime import datetime


def validate_task_title(title):
    if not title or not title.strip():
        return False, "Task title cannot be empty."
    if len(title.strip()) < 3:
        return False, "Task title must be at least 3 characters."
    return True, ""


def validate_task_description(description):
    if not description or not description.strip():
        return False, "Task description cannot be empty."
    if len(description.strip()) < 5:
        return False, "Task description must be at least 5 characters."
    return True, ""


def validate_due_date(due_date):
    if not due_date or not due_date.strip():
        return False, "Due date cannot be empty."

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True, ""
    except ValueError:
        return False, "Invalid date. Use YYYY-MM-DD."

from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress
)


def main():
    tasks = []

    while True:
        print("\n===== TASK MANAGEMENT SYSTEM =====")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. Track Progress")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")

            add_task(tasks, title, description, due_date)

        elif choice == "2":
            if not tasks:
                print("No tasks available.")
                continue

            for index, task in enumerate(tasks, start=1):
                status = "Completed" if task["completed"] else "Pending"
                print(f"{index}. {task['title']} - {status}")

            try:
                task_number = int(input("Enter task number: "))
                mark_task_as_complete(tasks, task_number)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "3":
            view_pending_tasks(tasks)

        elif choice == "4":
           progress = calculate_progress(tasks)
           print(progress)

        elif choice == "5":
            print("Thank you for using the Task Management System!")
            break

        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()

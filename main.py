"""Simple console task manager for the GitHub and Visual Studio assignment."""

from dataclasses import dataclass


@dataclass
class Task:
    title: str
    done: bool = False


def show_menu() -> None:
    print("\n=== PERSONAL TASK MANAGER ===")
    print("1. Show tasks")
    print("2. Add task")
    print("3. Mark task as completed")
    print("0. Exit")


def show_tasks(tasks: list[Task]) -> None:
    if not tasks:
        print("No tasks yet.")
        return

    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        status = "✓" if task.done else " "
        print(f"{number}. [{status}] {task.title}")


def add_task(tasks: list[Task]) -> None:
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    tasks.append(Task(title))
    print("Task added successfully.")


def complete_task(tasks: list[Task]) -> None:
    show_tasks(tasks)
    if not tasks:
        return

    try:
        number = int(input("Enter task number to complete: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1].done = True
            print("Task marked as completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main() -> None:
    tasks: list[Task] = []
    print("Welcome to Danylo Risnyi's Personal Task Manager!")
    print("Version 2.0 - branch_danylo")

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Unknown option. Please try again.")


if __name__ == "__main__":
    main()

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def load_tasks(filename="tasks.txt"):
    """
    Load tasks from a file and return as a list.
    If file doesn't exist or empty, return empty list
    """
    filepath = os.path.join(BASE_DIR, filename)
    try:
        with open(filepath, "r") as f:
            tasks = f.readlines()
        tasks = [task.strip() for task in tasks]
        return tasks
    except FileNotFoundError:
        return []


def save_tasks(task_list, filename="tasks.txt"):
    """
    Save the task list to a file
    Each task is written in a new line
    """
    filepath = os.path.join(BASE_DIR, filename)
    with open(filepath, "w") as f:
        for task in task_list:
            f.write(task + "\n")


def add_task(task_list, task):
    """Add a new task to the task list"""
    task_list.append(task)
    print(f"Task '{task}' added successfully!")


def remove_task(task_list, index):
    """Remove a task by index from the task list"""
    if 0 <= index < len(task_list):
        removed = task_list.pop(index)
        print(f"\nTask '{removed}' removed successfully!\n")
    else:
        print("Invalid task number!")


def show_tasks(task_list):
    """Display all tasks with numbering"""
    if not task_list:
        print("No tasks in the list")
    else:
        print("\n=== Taks List ===")
        for index, task in enumerate(task_list):
            print(f"{index+1}: {task}")


def mark_done(task_list, index):
    """Mark a task as done by adding '[DONE]' prefix"""
    if 0 <= index < len(task_list):
        task_list[index] = f"[DONE] {task_list[index]}"
        print(f"Task {index+1} marked as done!")
    else:
        print("Invalid task number")

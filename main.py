from functions import (
    add_task,
    remove_task,
    show_tasks,
    mark_done,
    load_tasks,
    save_tasks,
)


def main():
    task_list = load_tasks()

    while True:
        print("\n=== Task Manager Menu ===")
        print("1. Add task")
        print("2. Remove task")
        print("3. Show tasks")
        print("4. Mark task as done")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            task = input("Enter your task: ")
            add_task(task_list, task)
            save_tasks(task_list)

        elif choice == "2":
            show_tasks(task_list)
            try:
                index = int(input("Enter the task number too remove: ")) - 1
                remove_task(task_list, index)
                save_tasks(task_list)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "3":
            show_tasks(task_list)

        elif choice == "4":
            show_tasks(task_list)
            try:
                index = int(input("Enter the task number to mark as done: ")) - 1
                mark_done(task_list, index)
                save_tasks(task_list)
            except:
                print("\nPlease enter a valid number")

        elif choice == "5":
            print("Exiting Task Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()

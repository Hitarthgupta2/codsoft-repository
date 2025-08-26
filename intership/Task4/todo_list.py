def display_menu():
    """Prints the user menu options."""
    print("\n--- To-Do List Menu ---")
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Mark a task as complete")
    print("4. Delete a task")
    print("5. Exit")
    print("--")

def add_task(tasks):
    """Prompts for a task description and adds it to the list."""
    task_description = input("Enter the task description: ")
    task = {"description": task_description, "completed": False}
    tasks.append(task)
    print(f"Task '{task_description}' added successfully!")

def view_tasks(tasks):
    """Displays all current tasks with their status."""
    print("\n--- Your To-Do List ---")
    if not tasks:
        print("Your list is empty. Add a task to get started! ✨")
    else:
        for index, task in enumerate(tasks, start=1):
            status = "" if task["completed"] else ""
            print(f"{index}. {status} {task['description']}")
    print("--")

def mark_task_complete(tasks):
    """Marks an existing task as completed based on its number."""
    view_tasks(tasks)
    try:
        task_num = int(input("Enter the task number to mark as complete: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = True
            print(f"🎉 Task {task_num} has been marked as complete!")
        else:
            print("Invalid task number. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def delete_task(tasks):
    """Deletes a task from the list based on its number."""
    view_tasks(tasks)
    try:
        task_num = int(input("Enter the task number to delete: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            print(f"Task '{removed_task['description']}' has been deleted.")
        else:
            print("Invalid task number. Please try again.")
    except ValueError:
        print(" Invalid input. Please enter a number.")

def main():
    """The main function to run the To-Do List application."""
    tasks = [] 
    print("Welcome to your To-Do List Manager! ")

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_task_complete(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Thanks for using the To-Do List Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")
if __name__ == "__main__":
    main()
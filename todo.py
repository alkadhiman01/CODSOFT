# To-Do List Application

tasks = []

while True:
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == '2':
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == '3':
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

            remove = int(input("Enter task number to remove: "))

            if 1 <= remove <= len(tasks):
                removed_task = tasks.pop(remove - 1)
                print(f"Task '{removed_task}' removed successfully!")
            else:
                print("Invalid task number.")

    elif choice == '4':
        print("Exiting To-Do List App...")
        break

    else:
        print("Invalid choice. Please try again.")
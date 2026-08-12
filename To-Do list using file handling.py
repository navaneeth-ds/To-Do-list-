import os

while True:
    print("\n===== To-Do List =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")

        with open("tasks.txt", "a") as file:
            file.write(task + "\n")

        print("Task added successfully!")

    elif choice == "2":
        if not os.path.exists("tasks.txt"):
            print("No tasks found!")
        else:
            with open("tasks.txt", "r") as file:
                tasks = file.readlines()

            if len(tasks) == 0:
                print("No tasks found!")
            else:
                print("\n----- Your Tasks -----")

                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task.strip()}")

    elif choice == "3":
        if not os.path.exists("tasks.txt"):
            print("No tasks found!")
            continue

        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if len(tasks) == 0:
            print("No tasks found!")
            continue

        print("\n----- Your Tasks -----")

        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task.strip()}")

        try:
            task_number = int(input("Enter task number to mark as completed: "))

            if task_number < 1 or task_number > len(tasks):
                print("Invalid task number!")
            elif tasks[task_number - 1].startswith("[Done]"):
                print("Task is already completed!")
            else:
                tasks[task_number - 1] = "[Done] " + tasks[task_number - 1]

                with open("tasks.txt", "w") as file:
                    file.writelines(tasks)

                print("Task marked as completed!")

        except ValueError:
            print("Please enter a valid task number!")

    elif choice == "4":
        if not os.path.exists("tasks.txt"):
            print("No tasks found!")
            continue

        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if len(tasks) == 0:
            print("No tasks found!")
        else:
            print("\n----- Your Tasks -----")

            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task.strip()}")

            try:
                task_number = int(input("Enter task number to delete: "))

                if task_number < 1 or task_number > len(tasks):
                    print("Invalid task number!")
                else:
                    deleted_task = tasks.pop(task_number - 1).strip()

                    with open("tasks.txt", "w") as file:
                        file.writelines(tasks)

                    print(f"Task deleted successfully: {deleted_task}")

            except ValueError:
                print("Please enter a valid task number!")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")

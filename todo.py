tasks = []
done_tasks = []

while True:
    print("\nCommands: add, list, done, remove, quit")
    cmd = input("Enter command: ").lower()

    if cmd == "add":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added!")

    elif cmd == "list":
        if not tasks:
            print("No tasks yet")
        else:
            for i, t in enumerate(tasks, 1):
                if t in done_tasks:
                    print(f"{i}. done - {t}")
                else:
                    print(f"{i}. ...... - {t}")

    elif cmd == "done":
        num = input("Enter task number: ")
        if num.isdigit():
            num = int(num)
            if 0 < num <= len(tasks):
                done_tasks.append(tasks[num-1])
                print("Task marked as done!")
            else:
                print("Invalid number")
        else:
            print("Please enter a valid number")

    elif cmd == "remove":
        num = input("Enter task number: ")
        if num.isdigit():
            num = int(num)
            if 0 < num <= len(tasks):
                removed = tasks.pop(num-1)
                if removed in done_tasks:
                    done_tasks.remove(removed)
                print(f"Removed: {removed}")
            else:
                print("Invalid number")
        else:
            print("Please enter a valid number")

    elif cmd == "quit":
        print("Goodbye!")
        break

    else:
        print("Unknown command!")

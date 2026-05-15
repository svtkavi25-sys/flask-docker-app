tasks = []

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("✅ Task added")

    elif choice == "2":
        print("📋 Tasks:")
        for i, t in enumerate(tasks):
            print(f"{i+1}. {t}")

    elif choice == "3":
        print(tasks)
        index = int(input("Enter task number to remove: "))
        tasks.pop(index - 1)
        print("❌ Task removed")

    elif choice == "4":
        print("Bye 👋")
        break

    else:
        print("Invalid choice")

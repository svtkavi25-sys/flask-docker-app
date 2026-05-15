tasks = []

while True:
    print("\n1.Add")
    print("2.View")
    print("3.Exit")

    choice = input("Choose: ")

    if choice == "1":
        task = input("Task: ")
        tasks.append(task)

    elif choice == "2":
        print(tasks)

    elif choice == "3":
        break

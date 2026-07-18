tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == '1':
        task = input("Enter Task: ")
        tasks.append(task)

    elif choice == '2':
        if not tasks:
            print("No Tasks.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == '3':
        num = int(input("Task Number: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)

    elif choice == '4':
        break

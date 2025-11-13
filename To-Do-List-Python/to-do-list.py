tasks = []

def load_tasks():
    try:
        with open('tasks.txt', 'r') as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass 

def save_tasks():
    with open("tasks.txt", 'w') as file:
        for task in tasks:
            file.write(task + '\n')

def show_tasks():
    print("\nYour Tasks: ")
    if not tasks:
        print("You got no tasks! Yippieee :D\n")
        return

    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")
    print()


load_tasks()



while True:
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose what to do (1-4): ")

    if choice == '1':
        task = input("Enter the task: ")
        tasks.append(task)
        save_tasks()
        print("Task added :< \n")
    elif choice == '2':
        show_tasks()
    elif choice == '3':
        show_tasks()
        if len(tasks) != 0:
        
            index = int(input("Enter the task number to remove: ")) -1
            if 0 <= index < len(tasks):
                    tasks.pop(index)
                    save_tasks()
                    print("Task removed :D \n")
            else:
                 print("Invalid task number.\n")
        else:
            print("No tasks to remove.\n")
            
    elif choice == '4':
        print("Good luck with your tasks kiddo!")
        break
        
    else:
        print("Invalid choice, please try again.\n")



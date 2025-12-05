# Simple To-Do List Application in Python

to_do_list = []

def show_menu():
    print("\n====== TO-DO LIST MENU ======")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")
    print("==============================")

def add_task():
    task = input("Enter the new task: ")
    to_do_list.append({"task": task, "status": "Not Completed"})
    print("Task added successfully!")

def view_tasks():
    if not to_do_list:
        print("No tasks found!")
        return
    print("\nYour Tasks:")
    for i, item in enumerate(to_do_list, start=1):
        print(f"{i}. {item['task']} - {item['status']}")

def complete_task():
    view_tasks()
    if not to_do_list:
        return
    task_no = int(input("Enter task number to mark as completed: "))
    
    if 1 <= task_no <= len(to_do_list):
        to_do_list[task_no - 1]["status"] = "Completed"
        print("Task marked as completed!")
    else:
        print("Invalid task number!")

def delete_task():
    view_tasks()
    if not to_do_list:
        return
    task_no = int(input("Enter task number to delete: "))
    
    if 1 <= task_no <= len(to_do_list):
        removed = to_do_list.pop(task_no - 1)
        print(f"Deleted task: {removed['task']}")
    else:
        print("Invalid task number!")

# Main Program Loop
while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")
    
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting To-Do List. Goodbye!")
        break
    else:
        print("Invalid choice! Please select from 1-5.")


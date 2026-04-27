class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self):
        title = input("Enter task title: ")
        description = input("Enter task description: ")

        while True:
            priority = input("Enter priority (High/Medium/Low): ").capitalize()
            if priority in ["High", "Medium", "Low"]:
                break
            else:
                print("Invalid priority! Please enter High, Medium, or Low.")

        task = {
            "title": title,
            "description": description,
            "priority": priority
        }

        self.tasks.append(task)
        print("Task added successfully!\n")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.\n")
            return

        for i, task in enumerate(self.tasks, start=1):
            print(f"{i}. {task['title']} - {task['description']} [{task['priority']} Priority]")
        print()

    def delete_task(self):
        self.view_tasks()
        try:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(self.tasks):
                self.tasks.pop(num - 1)
                print("Task deleted successfully!\n")
            else:
                print("Invalid task number.\n")
        except ValueError:
            print("Please enter a valid number.\n")

    def update_priority(self):
        self.view_tasks()
        try:
            num = int(input("Enter task number to update priority: "))
            if 1 <= num <= len(self.tasks):

                while True:
                    new_priority = input("Enter new priority (High/Medium/Low): ").capitalize()
                    if new_priority in ["High", "Medium", "Low"]:
                        break
                    else:
                        print("Invalid priority! Try again.")

                self.tasks[num - 1]["priority"] = new_priority
                print("Task priority updated successfully!\n")
            else:
                print("Invalid task number.\n")
        except ValueError:
            print("Please enter a valid number.\n")


# Main Program
task_manager = TaskManager()

while True:
    print("===== Task Tracker =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Update Task Priority")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task_manager.add_task()
    elif choice == "2":
        task_manager.view_tasks()
    elif choice == "3":
        task_manager.delete_task()
    elif choice == "4":
        task_manager.update_priority()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Try again.\n")
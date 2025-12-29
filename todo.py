# Define the Task class

class Task:
    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    def mark_done(self):
        self.completed = True

    def __str__(self):
        status = "yes" if self.completed else "no"
        return f"[{status}] {self.title}"

# Define ToDoList class (Core Logic)

class ToDoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        self.tasks.append(Task(title))

    def view_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return
        
        for i, task in enumerate(self.tasks, 1):
            print(f"{i}. {task}")

    def mark_task_done(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_done()
        else:
            print("Invalid task number.")

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
        else:
            print("Invalid task number.")

    def save_tasks(self, filename="tasks.txt"):
        with open(filename, "w") as f:
            for task in self.tasks:
                f.write(f"{task.title}|{task.completed}\n")

    def load_tasks(self, filename="tasks.tst"):
        try:
            with open(filename, "r") as f:
                for line in f:
                    title, complete = line.strip().split("|")
                    self.tasks.append(Task(title, completed == "True"))
        except FileNotFoundError:
            pass

# Menu System
def show_menu():
    print("\n--- TO-DO LIST ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Save tasks")
    print("6. Exit")

# Main Program Loop
def main():
    todo = ToDoList()
    todo.load_tasks()

    while True:
        show_menu()
        choice = input("Choose an option (1-6): ")

        if choice == "1":
            title = input("Enter task  title: ")
            todo.add_task(title)

        elif choice == "2":
            todo.view_tasks()

        elif choice == "3":
            index = int(input("Task number: ")) - 1
            todo.mark_task_done(index)

        elif choice == "4":
            index = int(input("Task number: ")) - 1
            todo.delete_task(index)

        elif choice == "5":
            todo.save_tasks()
            print("Tasks saved.")

        elif choice == "6":
            todo.save_tasks()
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
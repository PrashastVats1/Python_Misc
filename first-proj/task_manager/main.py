from utils.file_ops import load_tasks, save_tasks
from utils.task import Task, TaskNumberError, EmptyTaskFileError
import argparse  #argparse: Standard library for command-line argument parsing

def display_menu():
    print("\nTask Manager")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Save Tasks")
    print("5. Load Tasks")
    print("6. Quit")

#Command-line arguments: Allows user to specify different task file
#Default behavior: Uses "tasks.json" if no file specified
#Usage example: python main.py --file my_tasks.json
def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    parser.add_argument("--file", type=str, default="tasks.json", help="Path to task file")
    args = parser.parse_args()

    filename = args.file
    tasks = []

    while True:  # Keep running until user chooses to quit
        display_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            if not tasks:  # Check if list is empty
                print("No tasks to display.")
            else:
                for idx, task in enumerate(tasks, start=1):  # Number tasks starting from 1
                    print(f"{idx}. {task}")  # Uses Task.__str__ method

#Input collection: Gets description, due date, and tags from user
#Tag processing: Splits by comma, strips whitespace, filters out empty strings
#due or None: If due is empty string, use None instead
        elif choice == "2":
            desc = input("Task description: ")
            due = input("Due date (optional): ")
            tags = input("Tags (comma-separated, optional): ").split(',')
            task = Task(desc, due_date=due or None, tags=[t.strip() for t in tags if t.strip()])
            tasks.append(task)
            print("Task added!")

#Error handling: Catches both conversion errors and out-of-range numbers
#Index conversion: User sees 1-based numbers, but lists use 0-based indexing
        elif choice == "3":
            try:
                num = int(input("Enter task number to delete: "))
                if num < 1 or num > len(tasks):
                    raise TaskNumberError("Invalid task number.")
                removed = tasks.pop(num - 1)  # Convert to 0-based index
                print(f"Deleted task: {removed}")
            except ValueError:  # int() conversion failed
                print("Please enter a valid number.")
            except TaskNumberError as e:
                print(f"❌ {e}")

#Calls the save function with current tasks
        elif choice == "4":
            save_tasks(tasks, filename)
            print("Tasks saved.")

#Replaces current tasks: Loaded tasks replace whatever was in memory
#Error handling: Specifically handles empty file error, catches others generically
        elif choice == "5":
            try:
                tasks = load_tasks(filename)
                print("Tasks loaded.")
            except EmptyTaskFileError as e:
                print(f"⚠️ {e}")
            except Exception as e:  # Catch any other errors
                print(f"Error loading tasks: {e}")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

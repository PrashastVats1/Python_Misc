import json
from .task import Task, EmptyTaskFileError

#Purpose: Saves list of Task objects to JSON file
#Process: Opens file in write mode, Converts each Task to dictionary using to_dict(), Saves as formatted JSON with 2-space indentation
#List comprehension: [task.to_dict() for task in tasks] converts all tasks
def save_tasks(tasks, filename="tasks.json"):
    with open(filename, "w") as f:
        json.dump([task.to_dict() for task in tasks], f, indent=2)

#Purpose: Loads tasks from JSON file back into Task objects
#Error handling: 1.File is empty → raise custom EmptyTaskFileError, 2.Data isn't a list → raise ValueError
#3.File doesn't exist → return empty list, start fresh, 4.Invalid JSON → raise ValueError
def load_tasks(filename="tasks.json"):
    try:
        with open(filename, "r") as f:
            content = f.read().strip()
            if not content:
                raise EmptyTaskFileError("The task file exists but is empty.")
            data = json.loads(content)
            if not isinstance(data, list):
                raise ValueError("Corrupted data format: Expected a list.")
            return [Task.from_dict(d) for d in data]
    except FileNotFoundError:
        print("⚠️ No saved task file found. Starting fresh.")
        return []
    except json.JSONDecodeError:
        raise ValueError("Could not decode tasks file. File may be corrupted.")
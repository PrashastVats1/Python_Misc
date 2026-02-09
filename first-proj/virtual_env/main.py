# import os
# import pickle
# from utils.task import Task

# tasks = []

# # --- Persistence Functions ---
# def save_tasks(filename="tasks.pkl"):
#     with open(filename, "wb") as f:
#         pickle.dump(tasks, f)

# def load_tasks(filename="tasks.pkl"):
#     global tasks
#     if os.path.exists(filename):
#         with open(filename, "rb") as f:
#             tasks = pickle.load(f)

# # --- Task Management ---
# def add_task(title):
#     tasks.append(Task(title))
#     save_tasks()

# def list_tasks():
#     for i, task in enumerate(tasks, 1):
#         print(f"{i}. {task}")

# def mark_done(index):
#     if 0 <= index < len(tasks):
#         tasks[index].completed = True
#         save_tasks()

# # --- App Start ---
# load_tasks()

# while True:
#     print("\n1. Add Task\n2. List Tasks\n3. Mark Done\n4. Exit")
#     choice = input("Choose: ")
#     if choice == "1":
#         add_task(input("Enter task: "))
#     elif choice == "2":
#         list_tasks()
#     elif choice == "3":
#         mark_done(int(input("Task number: ")) - 1)
#     elif choice == "4":
#         save_tasks()
#         break

import os
from utils.task import Task

tasks = []

# --- Persistence Functions (Text File) ---
def save_tasks_txt(filename="tasks.txt"):
    with open(filename, "w") as f:
        for task in tasks:
            f.write(f"{task.title}|{task.completed}\n")

def load_tasks_txt(filename="tasks.txt"):
    global tasks
    if os.path.exists(filename):
        with open(filename, "r") as f:
            for line in f:
                title, completed_str = line.strip().split("|")
                completed = completed_str == "True"
                tasks.append(Task(title, completed))

# --- Task Management ---
def add_task(title):
    tasks.append(Task(title))
    save_tasks_txt()

def list_tasks():
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")

def mark_done(index):
    if 0 <= index < len(tasks):
        tasks[index].completed = True
        save_tasks_txt()

# --- App Start ---
load_tasks_txt()

while True:
    print("\n1. Add Task\n2. List Tasks\n3. Mark Done\n4. Exit")
    choice = input("Choose: ")
    if choice == "1":
        add_task(input("Enter task: "))
    elif choice == "2":
        list_tasks()
    elif choice == "3":
        mark_done(int(input("Task number: ")) - 1)
    elif choice == "4":
        save_tasks_txt()
        break

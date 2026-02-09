# # Writing to a file
# with open("notes.txt", "w") as f:
#     f.write("Today I learned about file handling in Python.\n")

# # Appending to a file
# with open("notes.txt", "a") as f:
#     f.write("Appended another line.\n")

# # Reading from a file
# with open("notes.txt", "r") as f:
#     content = f.read()
#     print(content)
# # 'x' – exclusive create (error if file exists)
# try:
#     with open("notes.txt", "x") as f:
#         f.write("Exclusive create mode test.\n")
# except FileExistsError:
#     print("notes.txt already exists!")

# # 'b' – binary mode (reading image for example)
# with open("sample.png", "rb") as f:
#     data = f.read(10)
#     print("First 10 bytes:", data)

# import csv

# with open("people.csv", newline='') as csvfile:
#     reader = csv.reader(csvfile)
#     for row in reader:
#         print(row)

# import json

# # Save dict
# data = {"name": "John", "tasks": ["Learn Python", "Eat"]}
# with open("data.json", "w") as f:
#     json.dump(data, f)

# # Load dict
# with open("data.json", "r") as f:
#     loaded = json.load(f)
#     print(loaded)

# with open("goals.txt", "w") as f:
#     f.write("Rip and tear all the asurs!!\n")
#     f.write("Eat 50 baby asurs for breakfast then slaughter 5000 demons in narak\n")
#     f.write("Find a BFG 9000 to make it easier!\n")

# with open("goals.txt", "r") as f:
#     for i, line in enumerate(f, start=1):
#         print(f"Goal {i}: {line.strip()}")

# import csv

# # Open the CSV file
# with open("employees.csv", newline='') as csvfile:
#     reader = csv.reader(csvfile)
#     next(reader)  # ✅ Skip the header row

#     # Loop through the remaining rows
#     for row in reader:
#         name, role, department = row  # ✅ Unpack each row
#         print(f"{name} works as {role} in {department}")  # ✅ Clean output

# #using csv.DictReader
# with open("employees.csv", newline='') as csvfile:
#     reader = csv.DictReader(csvfile)
#     for row in reader:
#         print(f"{row['name']} works as {row['role']} in {row['department']}")

# import json

# # Save dict
# employees = {
#     "Alice": "Engineering",
#     "Bob": "Marketing",
#     "Charlie": "HR"
# }
# with open("employees.json", "w") as f:
#     json.dump(employees, f, indent=2)  # Pretty print with indent

# # 2. Load from JSON
# with open("employees.json", "r") as f:
#     loaded_data = json.load(f)
#     print(loaded_data)

# # 3. Display loaded data
# for name, dept in loaded_data.items():
#     print(f"{name} works in {dept}")

# #Use json.dumps() / json.loads() with strings (no files)
# import json

# # Convert dict to JSON string
# data = {"Alice": "Engineering", "Bob": "Marketing"}
# json_string = json.dumps(data, indent=2)
# print("As JSON string:\n", json_string)

# # Convert JSON string back to dict
# dict_from_string = json.loads(json_string)
# print("Back to dict:", dict_from_string)

#Save more complex data (e.g. list of employee dicts)
# import json

# employees = [
#     {"name": "Alice", "department": "Engineering"},
#     {"name": "Bob", "department": "Marketing"},
#     {"name": "Charlie", "department": "HR"},
# ]

# with open("employees_list.json", "w") as f:
#     json.dump(employees, f, indent=2)

# # Load and print
# with open("employees_list.json", "r") as f:
#     data = json.load(f)

# for emp in data:
#     print(f"{emp['name']} works in {emp['department']}")

# #Handle non-serializable types
# #json can only serialize basic types. If you try to dump a datetime or custom object, it’ll fail:
# import json
# from datetime import datetime

# data = {"timestamp": datetime.now()}

# # ❌ This will raise TypeError
# # json.dump(data, f)

# # ✅ Workaround: Convert manually
# data["timestamp"] = data["timestamp"].isoformat()
# json.dump(data, open("time.json", "w"), indent=2)

# # Print to console
# print(json.dumps(data, indent=2))

# # Custom exception class
# class EmptyFileError(Exception):
#     def __init__(self, message="The file exists but is empty."):
#         self.message = message
#         super().__init__(self.message)

# try:
#     # Try to open and read the file
#     with open("goals.txt", "r") as file:
#         content = file.read()

#         # Raise a custom error if file is empty
#         if not content.strip():
#             raise EmptyFileError()

# except FileNotFoundError:
#     print("❌ Error: The file 'mission.txt' was not found.")

# except EmptyFileError as e:
#     print(f"⚠️ Custom Error: {e}")

# except Exception as e:
#     print(f"❗ An unexpected error occurred: {e}")

# else:
#     # This runs only if no exception occurred
#     print("✅ File read successfully! Here's the content:\n")
#     print(content)

# finally:
#     # Always runs
#     print("🔚 File operation attempted (success or fail).")

# def read_file_or_warn(filename):
#     try:
#         with open(filename, "r") as file:
#             content = file.read()
#             if not content.strip():
#                 raise EmptyFileError()
#     except FileNotFoundError:
#         print(f"❌ Error: The file '{filename}' was not found.")
#     except EmptyFileError as e:
#         print(f"⚠️ Custom Error: {e}")
#     except Exception as e:
#         print(f"❗ An unexpected error occurred: {e}")
#     else:
#         print("✅ File read successfully!\n")
#         print(content)
#     finally:
#         print("🔚 File operation attempted.\n")

# read_file_or_warn("goals.txt")

# Custom exception
class TooManyHoursError(Exception):
    def __init__(self, hours, message="Working more than 16 hours breaks both spirit and labor laws."):
        self.hours = hours
        self.message = message
        super().__init__(f"{message} (You entered: {hours} hours)")

try:
    user_input = input("How many hours did you work today? ")
    hours = float(user_input)

    # Custom exception trigger
    if hours > 16:
        raise TooManyHoursError(hours)

    # Check ranges
    if hours < 4:
        print("You're slacking off!")
    elif 4 <= hours <= 8:
        print("Standard grind.")
    else:
        print("Overachiever... or exploited?")

except ValueError:
    print("❌ Invalid input. Please enter a number (e.g., 6 or 7.5).")

except TooManyHoursError as e:
    print(f"⚠️ Custom Error: {e}")

# class Employee:
#     def __init__(self, name, title):
#         self.name = name
#         self.title = title

#     def work(self):
#         print(f"{self.name} ({self.title}): Wanders aimlessly in the office.")

# class Intern(Employee):
#     def work(self):
#         print(f"{self.name} (Intern): Asked to fix the printer. Cries silently in a corner.")

# class Manager(Employee):
#     def work(self):
#         print(f"{self.name} (Manager): Holds a meeting to discuss why productivity is low.")

# class Engineer(Employee):
#     def work(self):
#         print(f"{self.name} (Engineer): Debugs one bug and accidentally creates three more.")

# class CEO(Employee):
#     def work(self):
#         print(f"{self.name} (CEO): Books a conference in Bali. Says it’s for 'team building'.")

# # Menu loop
# def main():
#     employees = []
#     while True:
#         print("\n🏢 Welcome to Corporate Dystopia Simulator™")
#         print("1. Hire an employee")
#         print("2. Watch them work")
#         print("3. Exit")

#         choice = input("Choose an option: ")

#         if choice == "1":
#             name = input("Enter employee's name: ")
#             print("Choose role: intern / manager / engineer / ceo")
#             role = input("Role: ").lower()

#             if role == "intern":
#                 employees.append(Intern(name, "Intern"))
#             elif role == "manager":
#                 employees.append(Manager(name, "Manager"))
#             elif role == "engineer":
#                 employees.append(Engineer(name, "Engineer"))
#             elif role == "ceo":
#                 employees.append(CEO(name, "CEO"))
#             else:
#                 print("That role doesn’t exist. Yet.")

#         elif choice == "2":
#             if not employees:
#                 print("No one works here. It’s a ghost town.")
#             for emp in employees:
#                 emp.work()

#         elif choice == "3":
#             print("Exiting... Late-stage capitalism awaits.")
#             break

#         else:
#             print("Invalid choice. The company doesn’t tolerate mistakes.")

# import json

# class Employee:
#     def __init__(self, name, title):
#         self.name = name
#         self.title = title

#     def work(self):
#         print(f"{self.name} ({self.title}): Wanders aimlessly in the office.")

#     def to_dict(self):
#         return {"name": self.name, "title": self.title}

# class Intern(Employee):
#     def work(self):
#         print(f"{self.name} (Intern): Asked to fix the printer. Cries silently in a corner.")

# class Manager(Employee):
#     def work(self):
#         print(f"{self.name} (Manager): Holds a meeting to discuss why productivity is low.")

# class Engineer(Employee):
#     def work(self):
#         print(f"{self.name} (Engineer): Debugs one bug and accidentally creates three more.")

# class CEO(Employee):
#     def work(self):
#         print(f"{self.name} (CEO): Books a conference in Bali. Says it’s for 'team building'.")

# # Role-to-class mapping
# role_map = {
#     "intern": Intern,
#     "manager": Manager,
#     "engineer": Engineer,
#     "ceo": CEO
# }

# employees = []

# # Load from file
# def load_employees():
#     try:
#         with open("employees.json", "r") as f:
#             data = json.load(f)
#             for item in data:
#                 cls = role_map.get(item["title"].lower(), Employee)
#                 employees.append(cls(item["name"], item["title"]))
#     except FileNotFoundError:
#         pass

# # Save to file
# def save_employees():
#     with open("employees.json", "w") as f:
#         json.dump([e.to_dict() for e in employees], f, indent=4)

# # Promote someone
# def promote_employee():
#     if not employees:
#         print("You don't have any employees yet.")
#         return

#     name = input("Enter the name of the employee to promote: ")
#     for emp in employees:
#         if emp.name.lower() == name.lower():
#             print("Available roles: intern, manager, engineer, ceo")
#             new_role = input("Promote to role: ").lower()
#             if new_role in role_map:
#                 employees.remove(emp)
#                 new_emp = role_map[new_role](emp.name, new_role.title())
#                 employees.append(new_emp)
#                 print(f"{emp.name} has been promoted to {new_role.title()}!")
#                 return
#             else:
#                 print("Invalid role.")
#                 return
#     print("Employee not found.")

# # Fire someone
# def fire_employee():
#     name = input("Enter the name of the employee to fire: ")
#     for emp in employees:
#         if emp.name.lower() == name.lower():
#             employees.remove(emp)
#             print(f"{emp.name} has been fired. Severance: 0 hugs.")
#             return
#     print("Employee not found.")

# # Main game loop
# def main():
#     load_employees()
#     while True:
#         print("\n🏢 Corporate Dystopia Simulator™")
#         print("1. Hire an employee")
#         print("2. Watch them work")
#         print("3. Promote someone")
#         print("4. Fire someone")
#         print("5. Save and Exit")

#         choice = input("Choose an option: ")

#         if choice == "1":
#             name = input("Enter employee's name: ")
#             print("Choose role: intern / manager / engineer / ceo")
#             role = input("Role: ").lower()

#             if role in role_map:
#                 employees.append(role_map[role](name, role.title()))
#                 print(f"{name} has joined the company as a {role.title()}. Welcome to the grind.")
#             else:
#                 print("That role doesn’t exist. Yet.")

#         elif choice == "2":
#             if not employees:
#                 print("No one works here. Just like real startups.")
#             for emp in employees:
#                 emp.work()

#         elif choice == "3":
#             promote_employee()

#         elif choice == "4":
#             fire_employee()

#         elif choice == "5":
#             save_employees()
#             print("Progress saved. The company thanks you for your sacrifice.")
#             break

#         else:
#             print("Invalid choice. HR has been notified.")

# # Run the game
# if __name__ == "__main__":
#     main()

import random

class Employee:
    def __init__(self, name, role="Junior Associate"):
        self.name = name
        self.role = role
        self.level = 1
        self.stress = 10  # 0 is relaxed, 100 is burnt out
        self.salary = 30000

    def status(self):
        print(f"\nStatus Report for {self.name}")
        print(f"Role: {self.role}")
        print(f"Level: {self.level}")
        print(f"Salary: ${self.salary}")
        print(f"Stress Level: {self.stress}/100\n")

    def promote(self):
        self.level += 1
        self.salary += 10000
        self.stress += 20
        self.role = f"Level {self.level} Corporate Drone"
        print(f"\nCongratulations {self.name}, you've been PROMOTED to {self.role}!")
        print("(You now have to attend 3 AM synergy calls and submit daily mood reports.)")

    def give_raise(self):
        self.salary += 5000
        self.stress += 10
        print(f"\nGood news {self.name}, you've received a RAISE!")
        print("(However, your food allowance has been cut in half to fund the raise.)")

    def recognize(self):
        self.stress += 15
        print(f"\n{self.name}, you've been EMPLOYEE OF THE MONTH!")
        print("(Enjoy mandatory motivational speaking at all team meetings.)")


def main():
    print("Welcome to CorpSim: The Dystopian Corporate Simulator")

    # Fallback for input() when not supported in environment
    try:
        name = input("Enter your name, brave employee: ")
    except OSError:
        print("Input not supported in this environment. Using default name.")
        name = "Test Subject"

    emp = Employee(name)

    while True:
        print("\nChoose an action:")
        print("1. View Status")
        print("2. Get Promoted")
        print("3. Get Raise")
        print("4. Get Recognized")
        print("5. Quit")

        try:
            choice = input("Enter choice (1-5): ")
        except OSError:
            print("Input not supported. Defaulting to Quit.")
            choice = "5"

        if choice == "1":
            emp.status()
        elif choice == "2":
            emp.promote()
        elif choice == "3":
            emp.give_raise()
        elif choice == "4":
            emp.recognize()
        elif choice == "5":
            print("\nLogging off. Remember: The Company Sees All.")
            break
        else:
            print("Invalid input. Try again.")

if __name__ == "__main__":
    main()

import json
import random

# === Stylized Output Helpers ===
def print_styled(text):
    print(f"\033[95m{text}\033[0m")

# === Random Events ===
random_events = [
    ("Office coffee replaced with decaf. Productivity -10%.", 5),
    ("CEO declares Monday is now ‘Mandatory Fun Day’. Morale plummets.", 10),
    ("AI automation replaces half the team. Stress +30 for survivors.", 30),
    ("All meetings moved to 6 AM sharp. Happiness evaporates.", 20),
    ("Company newsletter now mandatory reading. Every hour. Stress +15.", 15),
]

# === Employee Class ===
class Employee:
    def __init__(self, name, department="General"):
        self.name = name
        self.role = "Junior Associate"
        self.level = 1
        self.stress = 10
        self.salary = 30000
        self.department = department
        self.burned_out = False

    def status(self):
        print_styled(f"\n🧾 Status Report for {self.name}")
        print(f"📌 Role: {self.role}")
        print(f"📊 Level: {self.level}")
        print(f"💸 Salary: ${self.salary}")
        print(f"😬 Stress Level: {self.stress}/100")
        print(f"🏢 Department: {self.department}")

    def promote(self):
        self.level += 1
        self.salary += 10000
        self.stress += 20
        self.role = f"Level {self.level} Corporate Drone"
        print_styled(f"\n📈 PROMOTION ALERT: {self.name} is now {self.role}!")
        print("(Now attends 3 AM synergy calls and reviews 200-slide decks weekly.)")
        self.check_burnout()

    def give_raise(self):
        self.salary += 5000
        self.stress += 10
        print_styled(f"\n💵 RAISE GRANTED: {self.name} now earns more!")
        print("(However, meal vouchers are now expired.)")
        self.check_burnout()

    def recognize(self):
        self.stress += 15
        print_styled(f"\n🏆 EMPLOYEE OF THE MONTH: {self.name}!")
        print("(Enjoy giving daily motivational speeches.)")
        self.check_burnout()

    def take_vacation(self):
        self.stress -= 30
        self.salary -= 3000
        print_styled(f"\n🌴 VACATION TIME: {self.name} relaxes briefly.")
        print("(Salary docked for daring to take time off.)")
        if self.stress < 0:
            self.stress = 0

    def check_burnout(self):
        if self.stress >= 100:
            self.burned_out = True
            print_styled(f"\n🔥 {self.name} has BURNED OUT and is demoted to Intern!")
            self.level = 0
            self.salary = 20000
            self.role = "Intern"
            self.stress = 20

    def apply_random_event(self):
        event, stress_impact = random.choice(random_events)
        self.stress += stress_impact
        print_styled(f"\n📢 Corporate News: {event}")
        self.check_burnout()

# === Department Class ===
class Department:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)

    def report(self):
        print_styled(f"\n📂 Department Report: {self.name}")
        if not self.employees:
            print("No employees in this department.")
        for e in self.employees:
            e.status()

# === Main Loop ===
def main():
    print_styled("Welcome to CorpSim™: The Dystopian Corporate Simulator")
    departments = {}

    name = input("Enter your name, brave employee: ")
    dept_name = input("Choose your department (e.g., IT, HR, Marketing): ")
    if dept_name not in departments:
        departments[dept_name] = Department(dept_name)

    emp = Employee(name, dept_name)
    departments[dept_name].add_employee(emp)

    while True:
        print("\nChoose an action:")
        print("1. View Status")
        print("2. Get Promoted")
        print("3. Get Raise")
        print("4. Get Recognized")
        print("5. Take Vacation")
        print("6. View Department Report")
        print("7. Trigger Random Corporate Event")
        print("8. Quit")

        choice = input("Enter choice (1-8): ")

        if choice == "1":
            emp.status()
        elif choice == "2":
            emp.promote()
        elif choice == "3":
            emp.give_raise()
        elif choice == "4":
            emp.recognize()
        elif choice == "5":
            emp.take_vacation()
        elif choice == "6":
            departments[dept_name].report()
        elif choice == "7":
            emp.apply_random_event()
        elif choice == "8":
            print_styled("\nLogging off... Remember: The Company Sees All.")
            break
        else:
            print("Invalid input. Try again.")

if __name__ == "__main__":
    main()

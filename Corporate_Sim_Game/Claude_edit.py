import random
import json
from datetime import datetime

class Employee:
    def __init__(self, name, role="Junior Associate", department="General"):
        self.name = name
        self.role = role
        self.department = department
        self.level = 1
        self.stress = 10
        self.salary = 30000
        self.productivity = 50
        self.achievements = []
        self.days_worked = 0
        self.burnout_count = 0
        
    def status(self):
        stress_emoji = "😌" if self.stress < 30 else "😰" if self.stress < 70 else "💀"
        productivity_emoji = "🐌" if self.productivity < 30 else "🚀" if self.productivity > 70 else "⚡"
        
        print(f"\n📊 Status Report for {self.name}")
        print(f"🏷️  Role: {self.role}")
        print(f"🏢 Department: {self.department}")
        print(f"📈 Level: {self.level}")
        print(f"💰 Salary: ${self.salary:,}")
        print(f"🧠 Stress: {self.stress}/100 {stress_emoji}")
        print(f"⚡ Productivity: {self.productivity}/100 {productivity_emoji}")
        print(f"📅 Days Survived: {self.days_worked}")
        print(f"🔥 Burnouts: {self.burnout_count}")
        if self.achievements:
            print(f"🏆 Achievements: {', '.join(self.achievements)}")
        print()

    def work(self):
        base_messages = {
            "Junior Associate": "Stares at computer screen, pretending to understand Excel.",
            "Intern": "Asked to organize the supply closet. Finds three skeletons of previous interns.",
            "Manager": "Schedules a meeting to discuss scheduling more meetings.",
            "Senior Manager": "Writes a 50-page report on why reports are inefficient.",
            "Engineer": "Fixes one bug, creates three more, and calls it 'feature enhancement'.",
            "Senior Engineer": "Implements a solution so complex that only they understand it. Job security achieved.",
            "HR Representative": "Explains why the company pizza party counts as a 'substantial benefit'.",
            "CEO": "Makes a motivational video from their yacht about 'embracing the grind'."
        }
        
        # Level-based behavior modification
        if self.level > 5:
            return f"{self.name} ({self.role}): Too important to actually work. Delegates breathing to subordinates."
        elif self.level > 3:
            return f"{self.name} ({self.role}): Spends day in 'strategic thinking' (reading LinkedIn posts)."
        else:
            return f"{self.name} ({self.role}): {base_messages.get(self.role, base_messages['Junior Associate'])}"

    def promote(self):
        promotion_paths = {
            "Intern": "Junior Associate",
            "Junior Associate": "Associate",
            "Associate": "Senior Associate", 
            "Senior Associate": "Manager",
            "Manager": "Senior Manager",
            "Senior Manager": "Director",
            "Director": "VP",
            "VP": "Executive Vice President",
            "Executive Vice President": "Chief Something Officer",
            "Chief Something Officer": "CEO"
        }
        
        self.level += 1
        old_role = self.role
        self.role = promotion_paths.get(self.role, f"Level {self.level} Corporate Overlord")
        self.salary += random.randint(8000, 15000)
        self.stress += random.randint(15, 25)
        self.productivity -= random.randint(5, 15)  # Higher up = less actual work
        
        perks = [
            "a parking spot 2 inches closer to the building",
            "access to the 'premium' water cooler (same water, fancier label)",
            "a slightly larger cubicle (same size, different lighting)",
            "mandatory attendance at 6 AM 'sunrise synergy sessions'",
            "the privilege of working weekends 'for the team'",
            "a company phone that only works during business hours"
        ]
        
        print(f"\n🎉 PROMOTION ALERT! 🎉")
        print(f"{self.name} promoted from {old_role} to {self.role}!")
        print(f"New salary: ${self.salary:,}")
        print(f"Congratulations! You now get {random.choice(perks)}!")
        print("(Remember: With great power comes great meetings.)")
        
        # Achievement checking
        if self.level == 5:
            self.add_achievement("Middle Management Survivor")
        elif self.level == 10:
            self.add_achievement("Corporate Overlord")

    def give_raise(self):
        raise_amount = random.randint(2000, 8000)
        self.salary += raise_amount
        self.stress += random.randint(8, 15)
        
        catches = [
            "Your health insurance premium increased by the same amount.",
            "Parking is no longer free.",
            "You're now responsible for the office plants.",
            "Mandatory 'leadership training' every Saturday.",
            "You must now arrive 2 hours early for 'culture building'.",
            "Free lunch program cancelled to fund your raise."
        ]
        
        print(f"\n💰 RAISE NOTIFICATION! 💰")
        print(f"{self.name} received a ${raise_amount:,} raise!")
        print(f"New salary: ${self.salary:,}")
        print(f"However: {random.choice(catches)}")

    def recognize(self):
        self.stress += random.randint(10, 20)
        recognitions = [
            "Employee of the Month (you get a $5 gift card and public speaking anxiety)",
            "Team Player Award (you now do everyone else's work too)",
            "Innovation Champion (your ideas will be stolen and rebranded)",
            "Culture Carrier (mandatory enthusiasm for all company events)",
            "Synergy Superstar (you must use corporate buzzwords in every sentence)"
        ]
        
        recognition = random.choice(recognitions)
        print(f"\n🏆 RECOGNITION ALERT! 🏆")
        print(f"{self.name} has been awarded: {recognition}!")
        
        if "Employee of the Month" in recognition:
            self.add_achievement("Reluctant Star")

    def take_vacation(self):
        if self.stress > 20:
            self.stress -= random.randint(15, 30)
            self.salary -= random.randint(1000, 3000)
            vacation_experiences = [
                "Spent the whole time answering 'urgent' emails",
                "Boss called every day to 'check in'",
                "Came back to find your desk moved to the basement",
                "All your projects were reassigned to the intern",
                "Return to find the office has been 'reorganized' (your stuff is gone)"
            ]
            print(f"\n🏖️ VACATION REPORT 🏖️")
            print(f"{self.name} took a vacation!")
            print(f"Stress reduced, but {random.choice(vacation_experiences)}")
            print(f"Salary docked for 'missed opportunities'")
        else:
            print(f"{self.name} is not stressed enough to qualify for vacation.")
            print("(Company policy: Only burnt-out employees deserve rest)")

    def burnout(self):
        self.burnout_count += 1
        self.stress = 5
        self.role = "Intern"
        self.level = 1
        self.salary = 25000
        self.productivity = 30
        self.add_achievement("Burnout Survivor")
        
        print(f"\n🔥 BURNOUT EVENT! 🔥")
        print(f"{self.name} has experienced complete burnout!")
        print("You've been 'reset' to Intern level for your own wellbeing.")
        print("(The company cares about your mental health... when it affects productivity)")

    def add_achievement(self, achievement):
        if achievement not in self.achievements:
            self.achievements.append(achievement)
            print(f"🏆 Achievement Unlocked: {achievement}!")

    def to_dict(self):
        return {
            "name": self.name,
            "role": self.role,
            "department": self.department,
            "level": self.level,
            "stress": self.stress,
            "salary": self.salary,
            "productivity": self.productivity,
            "achievements": self.achievements,
            "days_worked": self.days_worked,
            "burnout_count": self.burnout_count
        }

    @classmethod
    def from_dict(cls, data):
        emp = cls(data["name"], data["role"], data["department"])
        emp.level = data.get("level", 1)
        emp.stress = data.get("stress", 10)
        emp.salary = data.get("salary", 30000)
        emp.productivity = data.get("productivity", 50)
        emp.achievements = data.get("achievements", [])
        emp.days_worked = data.get("days_worked", 0)
        emp.burnout_count = data.get("burnout_count", 0)
        return emp

class Department:
    def __init__(self, name):
        self.name = name
        self.employees = []
        self.morale = 50
        self.efficiency = 50
        self.budget = 100000

    def add_employee(self, employee):
        employee.department = self.name
        self.employees.append(employee)
        self.update_stats()

    def remove_employee(self, employee):
        if employee in self.employees:
            self.employees.remove(employee)
            self.update_stats()

    def update_stats(self):
        if not self.employees:
            self.morale = 0
            self.efficiency = 0
            return
            
        avg_stress = sum(emp.stress for emp in self.employees) / len(self.employees)
        avg_productivity = sum(emp.productivity for emp in self.employees) / len(self.employees)
        
        self.morale = max(0, 100 - avg_stress)
        self.efficiency = avg_productivity

    def status(self):
        morale_emoji = "😊" if self.morale > 70 else "😐" if self.morale > 30 else "😢"
        efficiency_emoji = "🚀" if self.efficiency > 70 else "⚡" if self.efficiency > 30 else "🐌"
        
        print(f"\n🏢 {self.name} Department Status")
        print(f"👥 Employees: {len(self.employees)}")
        print(f"😊 Morale: {self.morale:.1f}/100 {morale_emoji}")
        print(f"⚡ Efficiency: {self.efficiency:.1f}/100 {efficiency_emoji}")
        print(f"💰 Budget: ${self.budget:,}")

class Company:
    def __init__(self, name="Dystopian Corp"):
        self.name = name
        self.day = 1
        self.quarter = 1
        self.year = 2024
        self.departments = {
            "IT": Department("IT"),
            "HR": Department("HR"), 
            "Marketing": Department("Marketing"),
            "Finance": Department("Finance"),
            "Operations": Department("Operations")
        }
        self.total_revenue = 0
        self.lawsuits = 0
        
    def get_all_employees(self):
        employees = []
        for dept in self.departments.values():
            employees.extend(dept.employees)
        return employees

    def random_event(self):
        events = [
            ("☕ Coffee machine broken for 3 weeks. Productivity company-wide drops.", 
             lambda: self.affect_all_employees("productivity", -10)),
            
            ("🤖 AI automation replaces half the Marketing team. Survivors get trust issues.",
             lambda: self.department_event("Marketing", "stress", 20)),
            
            ("📧 Mandatory company-wide email about email etiquette. Irony level: Maximum.",
             lambda: self.affect_all_employees("stress", 5)),
            
            ("🎉 CEO declares 'Mandatory Fun Friday'. Attendance to fun is mandatory.",
             lambda: self.affect_all_employees("stress", 15)),
            
            ("💰 Budget cuts: Office supplies now include 'air' as a premium feature.",
             lambda: self.reduce_all_budgets(10000)),
            
            ("🏢 Office relocates to basement of abandoned mall. Natural lighting is now 'retro'.",
             lambda: self.affect_all_employees("productivity", -15)),
            
            ("📱 New company app tracks bathroom breaks. Privacy is so last century.",
             lambda: self.affect_all_employees("stress", 25)),
            
            ("🍕 Pizza party announced! Toppings: Kale and existential dread.",
             lambda: self.affect_all_employees("stress", 10)),
            
            ("⚖️ Class action lawsuit filed by former employees. Legal fees are 'character building'.",
             lambda: self.add_lawsuit()),
            
            ("🎭 Team building exercise: Trust falls into the abyss of corporate despair.",
             lambda: self.affect_all_employees("stress", 12))
        ]
        
        event_text, event_func = random.choice(events)
        print(f"\n📰 BREAKING NEWS: {event_text}")
        event_func()

    def affect_all_employees(self, stat, change):
        for emp in self.get_all_employees():
            current_val = getattr(emp, stat)
            setattr(emp, stat, max(0, min(100, current_val + change)))

    def department_event(self, dept_name, stat, change):
        if dept_name in self.departments:
            for emp in self.departments[dept_name].employees:
                current_val = getattr(emp, stat)
                setattr(emp, stat, max(0, min(100, current_val + change)))

    def reduce_all_budgets(self, amount):
        for dept in self.departments.values():
            dept.budget = max(0, dept.budget - amount)

    def add_lawsuit(self):
        self.lawsuits += 1

    def advance_time(self):
        self.day += 1
        if self.day > 90:  # Quarter ends
            self.day = 1
            self.quarter += 1
            if self.quarter > 4:
                self.quarter = 1
                self.year += 1
                print(f"\n🎊 Welcome to {self.year}! Same dystopia, new calendar!")
        
        # Daily stress for all employees
        for emp in self.get_all_employees():
            emp.days_worked += 1
            emp.stress += random.randint(1, 3)
            
            # Check for burnout
            if emp.stress >= 100:
                emp.burnout()
        
        # Update department stats
        for dept in self.departments.values():
            dept.update_stats()
        
        # Random events happen ~20% of days
        if random.random() < 0.2:
            self.random_event()

    def company_status(self):
        total_employees = len(self.get_all_employees())
        avg_stress = sum(emp.stress for emp in self.get_all_employees()) / max(1, total_employees)
        avg_productivity = sum(emp.productivity for emp in self.get_all_employees()) / max(1, total_employees)
        
        print(f"\n🏢 {self.name} - Q{self.quarter} {self.year}, Day {self.day}")
        print(f"👥 Total Employees: {total_employees}")
        print(f"😰 Average Stress: {avg_stress:.1f}/100")
        print(f"⚡ Average Productivity: {avg_productivity:.1f}/100")
        print(f"⚖️ Active Lawsuits: {self.lawsuits}")
        print(f"💰 Total Company Value: ${random.randint(100000, 1000000):,} (fictional)")

def save_game(company):
    game_data = {
        "company_name": company.name,
        "day": company.day,
        "quarter": company.quarter,
        "year": company.year,
        "lawsuits": company.lawsuits,
        "departments": {}
    }
    
    for dept_name, dept in company.departments.items():
        game_data["departments"][dept_name] = {
            "morale": dept.morale,
            "efficiency": dept.efficiency,
            "budget": dept.budget,
            "employees": [emp.to_dict() for emp in dept.employees]
        }
    
    with open("dystopian_corp_save.json", "w") as f:
        json.dump(game_data, f, indent=2)
    print("💾 Game saved! Your corporate dystopia persists...")

def load_game():
    try:
        with open("dystopian_corp_save.json", "r") as f:
            data = json.load(f)
        
        company = Company(data["company_name"])
        company.day = data["day"]
        company.quarter = data["quarter"] 
        company.year = data["year"]
        company.lawsuits = data["lawsuits"]
        
        for dept_name, dept_data in data["departments"].items():
            dept = company.departments[dept_name]
            dept.morale = dept_data["morale"]
            dept.efficiency = dept_data["efficiency"]
            dept.budget = dept_data["budget"]
            
            for emp_data in dept_data["employees"]:
                emp = Employee.from_dict(emp_data)
                dept.add_employee(emp)
        
        print("💾 Game loaded! Welcome back to the grind...")
        return company
    except FileNotFoundError:
        print("💾 No save file found. Starting fresh dystopia...")
        return Company()

def main():
    print("🏢" + "="*50 + "🏢")
    print("   CORPORATE DYSTOPIA SIMULATOR: DELUXE EDITION")
    print("      'Where Dreams Go to Fill Out Paperwork'")
    print("🏢" + "="*50 + "🏢")
    
    company = load_game()
    
    while True:
        print(f"\n{'='*20} MAIN MENU {'='*20}")
        print("1. 👥 Hire Employee")
        print("2. 👀 Watch Employees Work")
        print("3. 📊 View Employee Status")
        print("4. 🆙 Promote Employee")
        print("5. 💰 Give Raise")
        print("6. 🏆 Recognize Employee")
        print("7. 🏖️ Send Employee on Vacation")
        print("8. 🔥 Fire Employee")
        print("9. 🏢 Department Overview")
        print("10. 📈 Company Status")
        print("11. ⏰ Advance Time")
        print("12. 💾 Save & Exit")
        
        try:
            choice = input("\n🤔 Choose your corporate action: ").strip()
        except (EOFError, KeyboardInterrupt):
            choice = "12"
        
        if choice == "1":
            name = input("👤 Enter employee name: ").strip() or "New Hire"
            
            print("\n🏢 Available Departments:")
            for i, dept in enumerate(company.departments.keys(), 1):
                print(f"{i}. {dept}")
            
            dept_choice = input("🏢 Choose department (number): ").strip()
            dept_names = list(company.departments.keys())
            
            try:
                dept_name = dept_names[int(dept_choice) - 1]
            except (ValueError, IndexError):
                dept_name = "IT"  # Default
            
            roles = ["Intern", "Junior Associate", "Associate", "Manager", "Engineer", "HR Representative"]
            print(f"\n🎭 Available roles: {', '.join(roles)}")
            role = input("🎭 Choose role: ").strip() or "Junior Associate"
            
            emp = Employee(name, role, dept_name)
            company.departments[dept_name].add_employee(emp)
            print(f"\n✅ {name} hired as {role} in {dept_name}!")
            print("Welcome to the machine... 🤖")

        elif choice == "2":
            employees = company.get_all_employees()
            if not employees:
                print("\n👻 Office is empty. Even the ghosts quit.")
            else:
                print("\n👀 WORK OBSERVATION REPORT:")
                print("-" * 40)
                for emp in employees:
                    print(emp.work())

        elif choice == "3":
            employees = company.get_all_employees()
            if not employees:
                print("\n👻 No employees to stalk... I mean, monitor.")
            else:
                print(f"\n👤 Select employee (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    print(f"{i}. {emp.name} ({emp.role})")
                
                try:
                    emp_idx = int(input("👤 Employee number: ")) - 1
                    employees[emp_idx].status()
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Try again.")

        elif choice == "4":
            employees = company.get_all_employees()
            if not employees:
                print("\n👻 No one to promote. Promote yourself to 'Lonely CEO'.")
            else:
                print(f"\n🆙 Select employee to promote (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    print(f"{i}. {emp.name} ({emp.role})")
                
                try:
                    emp_idx = int(input("🆙 Employee number: ")) - 1
                    employees[emp_idx].promote()
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Promotion denied.")

        elif choice == "5":
            employees = company.get_all_employees()
            if not employees:
                print("\n💰 Can't give raises to imaginary employees.")
            else:
                print(f"\n💰 Select employee for raise (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    print(f"{i}. {emp.name} (${emp.salary:,})")
                
                try:
                    emp_idx = int(input("💰 Employee number: ")) - 1
                    employees[emp_idx].give_raise()
                except (ValueError, IndexError):
                    print("❌ Invalid selection. No raise for you!")

        elif choice == "6":
            employees = company.get_all_employees()
            if not employees:
                print("\n🏆 No one to recognize. You recognize yourself. Awkward.")
            else:
                print(f"\n🏆 Select employee to recognize (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    print(f"{i}. {emp.name} ({emp.role})")
                
                try:
                    emp_idx = int(input("🏆 Employee number: ")) - 1
                    employees[emp_idx].recognize()
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Recognition revoked.")

        elif choice == "7":
            employees = company.get_all_employees()
            if not employees:
                print("\n🏖️ No one to send on vacation. You're already living the dream.")
            else:
                print(f"\n🏖️ Select employee for vacation (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    stress_indicator = "🔥" if emp.stress > 70 else "😰" if emp.stress > 40 else "😌"
                    print(f"{i}. {emp.name} (Stress: {emp.stress}/100) {stress_indicator}")
                
                try:
                    emp_idx = int(input("🏖️ Employee number: ")) - 1
                    employees[emp_idx].take_vacation()
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Vacation cancelled.")

        elif choice == "8":
            employees = company.get_all_employees()
            if not employees:
                print("\n🔥 No one left to fire. Peak efficiency achieved.")
            else:
                print(f"\n🔥 Select employee to fire (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    print(f"{i}. {emp.name} ({emp.role})")
                
                try:
                    emp_idx = int(input("🔥 Employee number: ")) - 1
                    emp = employees[emp_idx]
                    company.departments[emp.department].remove_employee(emp)
                    print(f"\n🔥 {emp.name} has been terminated.")
                    print("Severance package: One (1) box of tissues and our thoughts & prayers.")
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Firing squad delayed.")

        elif choice == "9":
            print("\n🏢 DEPARTMENT OVERVIEW:")
            print("=" * 50)
            for dept in company.departments.values():
                dept.status()

        elif choice == "10":
            company.company_status()

        elif choice == "11":
            company.advance_time()
            print(f"\n📅 Time advanced! Current: Q{company.quarter} {company.year}, Day {company.day}")

        elif choice == "12":
            save_game(company)
            print("\n👋 Logging off...")
            print("Remember: The company sees all, knows all, and bills you for all.")
            print("Thank you for your service to Corporate Dystopia Inc.™")
            break

        else:
            print("❌ Invalid choice. The system has noted your incompetence.")

if __name__ == "__main__":
    main()
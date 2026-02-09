# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         print(f"Hi, I'm {self.name} and I'm {self.age} years old.")

# # Usage
# p1 = Person("Alice", 30)
# p1.greet()

# class Car:
#     def __init__(car, brand, model):
#         car.brand = brand
#         car.model = model
    
#     def drive(car):
#         print(f"Driving {car.brand} {car.model}")
# c1 = Car("Tesla", "Model S")
# c1.drive()

# class Dog:
#     species = "Canis familiaris"  # class variable

#     def __init__(self, name):
#         self.name = name  # instance variable

# d1 = Dog("Rex")
# d2 = Dog("Buddy")

# print(d1.name, d2.name)       # Rex Buddy
# print(d1.species, d2.species) # Canis familiaris Canis familiaris

# class Student:
#     schoolName = "School of Rote Learners to stamp out creativity in kids :)!" #class variable

#     def __init__(self, name, grade):
#         self.name = name  #instance variable
#         self.grade = grade

# s1 = Student("Bakra No.1", "Bali 1")
# s2 = Student("Bakra No.2", "Bali 2")
# print(f"{s1.name} studies in Grade: {s1.grade}")
# print(f"{s2.name} studies in Grade: {s2.grade}")
# print(f"{s1.name} studies in {s1.schoolName} and {s2.name} studies in {s2.schoolName} which means they both study in the same school. Can you not see the code to understand that part?")

# class Animal:
#     def speak(self):
#         print("I make a sound.")

# class Dog(Animal):
#     def speak(self):
#         print("Woof!")

# class Cat(Animal):
#     def speak(self):
#         print("Meow!")

# a = Animal()
# d = Dog()
# c = Cat()

# for animal in [a, d, c]:
#     animal.speak()

# class Employee:
#     def work(self):
#         print("What I do: ")

# class Manager(Employee):
#     def work(self):
#         print("Manager: Company is your family! So forget about health and devote yourself to the company and nothing else! Hail the company!!")
# class Engineer(Employee):
#     def work(self):
#         print("Engineer: <in monotone> Company is my family, the company is above everything, I shall do everything to make it great. Hail Company -_-")

# a = Employee()
# b = Manager()
# c = Engineer()
# for employee in [a,b,c]:
#     employee.work()

# class Employee:
#     def __init__(self, name, department):
#         self.name = name
#         self.department = department
#         pass
#     def introduce(self):
#         print(f"Hi, My name is {self.name} from {self.department}. Hail Company!!")
#         pass
#     def work(self):
#         print("HR: I just exist and breathe free air and eat free food. I dont have anything at home. All for the company. Hail Company!")
        
# class Manager(Employee):
#     def work(self):
#         print("Manager: Company is your family! So forget about health and devote yourself to the company and nothing else! Hail the company!!")
# class Engineer(Employee):
#     def work(self):
#         print("Engineer: <in monotone> Company is my family, the company is above everything, I shall do everything to make it great. Hail Company -_-")
# a = Employee("Boot Licker","HR")
# b = Manager("Mr. Manager", "Management")
# c = Engineer("The Patsy", "Engineer")
# for employee in [a,b,c]:
#     employee.introduce()
#     employee.work()

# class Employee:
#     def __init__(self, name):
#         self.name = name

# class Manager(Employee):
#     def __init__(self, name, team_size):
#         super().__init__(name)
#         self.team_size = team_size
#         pass
#     def __str__(self):
#         return f"Manager {self.name} handles {self.team_size} people"
# m = Manager("Alice", 5)
# print(m)

# class Employee:
#     def __init__(self, name):
#         self.name = name

#     def get_role(self):
#         return "Employee"

# class Manager(Employee):
#     def __init__(self, name, team_size):
#         super().__init__(name)
#         self.team_size = team_size

#     def get_role(self):
#         return "Manager"

#     def __str__(self):
#         return f"{self.get_role()} {self.name} handles {self.team_size} people."

# e = Employee("Bob")
# m = Manager("Alice", 5)

# print(e.get_role())  # Employee
# print(m.get_role())  # Manager
# print(m)             # Manager Alice handles 5 people.

# class Employee:
#     def __init__(self, name):
#         self.name = name

#     def promote(self, team_size):
#         return Manager(self.name, team_size)

#     def __str__(self):
#         return f"Employee {self.name}"

# class Manager(Employee):
#     def __init__(self, name, team_size):
#         super().__init__(name)
#         self.team_size = team_size

#     def __str__(self):
#         return f"Manager {self.name} handles {self.team_size} people."

# e = Employee("Charlie")
# print(e)  # Employee Charlie

# m = e.promote(4)
# print(m)  # Manager Charlie handles 4 people.

# class Manager(Employee):
#     def __init__(self, name, team_size):
#         super().__init__(name)
#         self.team_size = team_size

#     def __str__(self):
#         return f"Manager {self.name} handles {self.team_size} people."

#     def __repr__(self):
#         return f"Manager(name='{self.name}', team_size={self.team_size})"
# m = Manager("Alice", 5)
# print(str(m))   # Manager Alice handles 5 people.
# print(repr(m))  # Manager(name='Alice', team_size=5)

# class Employee:
#     def __init__(self, name):
#         self.name = name

#     def introduce(self):
#         print(f"Hi, I'm {self.name}. I work here.")

# class Manager(Employee):
#     def __init__(self, name, team_size):
#         super().__init__(name)
#         self.team_size = team_size

#     def introduce(self):
#         print(f"Hi, I'm Manager {self.name}. I manage a team of {self.team_size} people.")

# class SeniorManager(Manager):
#     def __init__(self, name, team_size, region):
#         super().__init__(name, team_size)  # use super here
#         self.region = region

#     def introduce(self):
#         print(f"Hi, I am Senior Manager {self.name}. I manage a team of {self.team_size} people in the {self.region} region.")

# s = SeniorManager("Alice", 5, "West")
# s.introduce()

# class Book:
#     def __init__(self, title, pages):
#         self.title = title
#         self.pages = pages

#     def __str__(self):
#         return f"{self.title} ({self.pages} pages)"

#     def __len__(self):
#         return self.pages

# book = Book("Python 101", 350)
# print(book)       # Python 101 (350 pages)
# print(len(book))  # 350

# #Make a class Movie with title, duration, and override __str__, __len__.
# class Movie:
#     def __init__(self, title, duration):
#         self.title = title
#         self.duration = duration
        
#     def __str__(self):
#         return f"{self.title}: {self.duration} minutes"
#     def __len__(self):
#         return self.duration

# movie = Movie("Final Destination Bloodlines", 155)
# print(movie)
# print(len(movie))

import math_utils
print(math_utils.add(10, 5))  # 15

import geometry
print(geometry.area_circle(5))
print(geometry.perimeter_square(5))
# main.py
#import requests

# print("Hello from your virtual environment!")

# x = 5               # int
# pi = 3.14           # float
# name = "Alice"      # str
# is_happy = True     # bool
# age = 20

# Collections
# nums = [1, 2, 3]                      # list
# person = {"name": "Bob", "age": 30}  # dict
# colors = ("red", "blue")             # tuple
# unique_ids = {1, 2, 3}               # set

# person ={
#     "name": "Prashast Vats",
#     "age": 25,
#     "language": "Python",
#     "ctc": "25 LPA"
# }
# print(person)

# for key, value in person.items():
#     print(f"{key.capitalize()}: {value}")

# for key, value in person.items():
#     print(f"{key}: {value} (type: {type(value)})")

# if age >= 18:
#     print("Adult")
# else:
#     print("Minor")

# for i in range(5):
#     print("Loop",i)

# while x>0:
#     print("Counting", x)
#     x -= 1

# for count in range(21):
#     if count%3==0 and count%5==0:
#         print("FizzBuzz")
#     elif count%3==0:
#         print("Fizz")
#     elif count%5==0:
#         print("Buzz")
#     else:
#         print(count)

# def greet(name):
#     return f"Hello, {name}!!"

# print(greet("Alice"))

# def add(x, y=10):
#     return x+y

# print(add(10))

# x=15
# def is_prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
# if is_prime(x):
#     print(x," is a prime number")
# else:
#     print(x, " is not a prime number")
# x=5
# y=10
# def factorial_iterative(n):
#     result=1
#     for i in range(1, n+1):
#         result *= i
#     return result

# def factorial_recursive(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial_recursive(n - 1)

# print(factorial_iterative(x))
# print(factorial_recursive(y))

# import math
# print(math.factorial(5))  # 120
# n=37
# print(int(n**0.5))

# def is_prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# def factorial_recursive(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial_recursive(n - 1)

# while True:
#     print("\n--- MENU ---")
#     print("1. Check if a number is Prime")
#     print("2. Calculate Factorial")
#     print("3. Exit")

#     choice = input("Enter your choice (1/2/3): ")

#     if choice == '1':
#         num = int(input("Enter a number to check for prime: "))
#         if is_prime(num):
#             print(f"{num} is a Prime number!")
#         else:
#             print(f"{num} is NOT a Prime number.")

#     elif choice == '2':
#         num = int(input("Enter a number to calculate factorial: "))
#         if num < 0:
#             print("Factorial is not defined for negative numbers.")
#         else:
#             result = factorial_recursive(num)
#             print(f"Factorial of {num} is {result}")

#     elif choice == '3':
#         print("Exiting program. Goodbye!")
#         break

#     else:
#         print("Invalid choice! Please enter 1, 2, or 3.")

# List comprehension of squares: write this:
# squares = [x**2 for x in range(5)]
# print(squares)
#instead of this:
# squares = []
# for x in range(5):
#     squares.append(x**2)
# Dictionary comprehension of numbers and their squares
# squares_dict = {x: x**2 for x in range(5)}
# print(squares_dict)

#comprehension is a compact and readable way to create sequences so, for ex: Instead of writing a full loop, you do it in one line.
#list comprehension
# evens = [x for x in range(1, 101) if x % 2 == 0]
# print(evens)
# #dict comprehension: x: "even" if x % 2 == 0 else "odd" → create a key-value pair
# even_odd_map = {x: "even" if x % 2 == 0 else "odd" for x in range(1, 101)}
# print(even_odd_map)
#set comprehension creates a set — a collection of unique values.
# unique_lengths = {len(word) for word in ["hi", "hello", "hey", "hi"]}
# #since hi came twice, only one was taken.
# print(unique_lengths)
# #comprehension with condition
# evens = [x for x in range(1, 11) if x % 2 == 0]
# print(evens)

# try:
#     result = 10 / 0
# except ZeroDivisionError:
#     print("Cannot divide by zero!")

# def exception_handling(x, y):
#     try:
#         result = x / y
#         return print("Result:", result)
#     except ZeroDivisionError:
#         return print("❌ Cannot divide by zero.")
#     except TypeError:
#         return print("❌ Invalid data types for division.")
#     except Exception as e:
#         return print("⚠️ Some other error occurred:", type(e).__name__)

# print(exception_handling(10,17))

# class CustomError(Exception):
#     pass

# def test_custom(x):
#     if x < 0:
#         raise CustomError("Negative values are not allowed!")
#     return x * 2

# try:
#     print(test_custom(-5))
# except CustomError as e:
#     print("Caught a custom error:", e)

# class InputTooSmallError(Exception):
#     def __init__(self, value, message="Value is too small"):
#         self.value = value
#         self.message = message
#         super().__init__(f"{message}: {value}")

# def validate_input(x):
#     if x < 10:
#         raise InputTooSmallError(x)

# try:
#     validate_input(5)
# except InputTooSmallError as e:
#     print("Custom exception:", e)

# # Custom exception for invalid input
# class NegativeInputError(Exception):
#     def __init__(self, value):
#         super().__init__(f"Negative input is not allowed: {value}")

# # Function to check prime
# def is_prime(n):
#     if n < 0:
#         raise NegativeInputError(n)
#     if n <= 1:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# # Function to calculate factorial recursively
# def factorial(n):
#     if n < 0:
#         raise NegativeInputError(n)
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1)

# # Menu-driven app
# def main():
#     while True:
#         print("\n==== MENU ====")
#         print("1. Check if number is Prime")
#         print("2. Calculate Factorial")
#         print("3. Exit")

#         choice = input("Enter your choice (1/2/3): ")

#         if choice == '3':
#             print("Goodbye!")
#             break

#         try:
#             num_input = input("Enter a number: ")
#             number = int(num_input)

#             if choice == '1':
#                 if is_prime(number):
#                     print(f"{number} is a prime number.")
#                 else:
#                     print(f"{number} is NOT a prime number.")

#             elif choice == '2':
#                 result = factorial(number)
#                 print(f"Factorial of {number} is {result}")

#             else:
#                 print("⚠️ Invalid choice. Please enter 1, 2, or 3.")

#         except ValueError:
#             print("❌ That wasn't a valid number. Please enter integers only.")
#         except NegativeInputError as e:
#             print("❌", e)
#         except Exception as e:
#             print("❌ Unexpected error:", type(e).__name__, "-", e)

# # Run the program
# main()

# Writing
# with open("sample.txt", "w") as f:
#     f.write("Hello Python!")

# # Reading
# with open("sample.txt", "r") as f:
#     content = f.read()
#     print(content)

# lines = [
#     "Today I want to become the Flash!\n",
#     "Today I wanna build a snowman :)\n",
#     "Today I wanna break through the ceiling with a bowling bowl!!\n",
#     "Today I wanna isekaito Marvel!\n",
#     "Today I wanna fight some terrorists with nothing but a pencil and a sharpie!!\n"
# ]
#w for writing into file
# with open("sample.txt", "w") as f:
#     f.writelines(lines)
#r for reading file
# with open("sample.txt", "r") as f:
#     content = f.read()
#     print(content)
#a for appending file, adds line at end without appending
# with open("sample.txt", "a") as f:
#     f.write("Today I want to rewrite the stars!\n")
# #to read line by line
# with open("sample.txt", "r") as f:
#     for line in f:
#         print(line, end="")  # 'end=""' avoids double newlines
# with open("sample.txt", "r") as f:
#     lines = f.readlines()
#     for line in lines:
#         print(line.strip())  # removes the trailing newline
# # "r+" → Read + Write (doesn't clear the file, starts from beginning)
# # "w+" → Write + Read (clears file first!)
# # "a+" → Append + Read (writes at the end)
# with open("sample.txt", "a+") as f:
#     f.write("Today I want to learn Python with style!\n")
#     f.seek(0)  # move to beginning if you want to read after writing
#     print(f.read())
# try:
#     with open("does_not_exist.txt", "r") as f:
#         print(f.read())
# except FileNotFoundError:
#     print("⚠️ File not found! Please check the name.")

# def main():
#     name = input("Enter your Name: ")
#     goals=[] # use a list to store multiple goals
#     for i in range(3):
#         goal = input(f"Enter goal #{i+1}: ")
#         goals.append(goal)
#     # Dictionary to store name and goals
#     name_goals_map = {
#         "Name": name,
#         "Goals": goals
#     }
#     # Write to file as string
#     with open("sample.txt","w") as f:
#         f.write(str(name_goals_map)) # convert dict to string before writing
#     # Read and display the file content
#     with open("sample.txt", "r") as f:
#         content = f.read()
#         print("\n📄 File Content:")
#         print(content)

# #calling main fn
# main()

msg = "Hello from the other side!!"
print(msg.capitalize())
print(msg.split())
print(msg)
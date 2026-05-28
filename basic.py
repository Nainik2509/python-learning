# This is a comment - Python ignores this line
print("Hello, World!")
print("Welcome to Python!")

# 3. Variables and Data Types
# Variables - containers for storing data
name = "Nainik"           # String (text)
age = 25                # Integer (whole number)
height = 5.6            # Float (decimal number)
is_student = True       # Boolean (True/False)

# Print variables
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is student:", is_student)

# You can change variable values
age = 27
print("New age:", age)

# Data Types in Detail:
# 1. Strings (Text)
first_name = "Nainik"
last_name = 'Mehta'  # Single or double quotes work
full_name = first_name + " " + last_name  # String concatenation
print(full_name)

# 2. Numbers
whole_number = 42        # Integer
decimal_number = 3.14    # Float
result = whole_number + decimal_number
print(result)

# 3. Boolean
is_sunny = True
is_raining = False
print(is_sunny and is_raining)  # False

# 4. Check data type
print(type(name))        # <class 'str'>
print(type(age))         # <class 'int'>
print(type(height))      # <class 'float'>
print(type(is_raining))      # <class 'float'>

# 4. Getting Input from Users
# Getting user input
user_name = input("What's your name? ")
user_age = input("How old are you? ")

print(f"Hello {user_name}!")
print(f"You are {user_age} years old!")

# Convert input to numbers
age_number = int(user_age)  # Convert string to integer
next_year = age_number + 1
print(f"Next year you'll be {next_year}!")

# 5. Basic Operations
# Arithmetic Operations
a = 10
b = 3

print(f"Addition: {a} + {b} = {a + b}")       # 13
print(f"Subtraction: {a} - {b} = {a - b}")    # 7
print(f"Multiplication: {a} * {b} = {a * b}") # 30
print(f"Division: {a} / {b} = {a / b}")       # 3.333...
print(f"Floor Division: {a} // {b} = {a // b}") # 3
print(f"Modulus: {a} % {b} = {a % b}")        # 1
print(f"Exponent: {a} ** {b} = {a ** b}")     # 1000

# String Operations
greeting = "Hello"
name = "World"
message = greeting + " " + name + "!"
print(message)

# String repetition
stars = "*" * 10
print(stars)  # **********
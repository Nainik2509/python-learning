# 🏃‍♂️ Practice Exercises for Week 1:
# Exercise 1: Personal Information

# Write a program that asks for user's information and displays it nicely
name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")

print("\n--- Personal Information ---")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"In 10 years, you'll be {age + 10} years old!")


# Exercise 2: Simple Calculator
# Create a simple calculator
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"\n{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")

# Exercise 3: Temperature Converter
# Convert Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")
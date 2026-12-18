
# 1. File Handling (Write & Read)
print("--- 1. File Handling ---")
with open("sample.txt", "w") as f:
    f.write("Hello from Python File Handling!\n")

with open("sample.txt", "r") as f:
    print("File Content:", f.read().strip())


# 2. Exception Handling (try, except, else, finally)
print("\n--- 2. Exception Handling ---")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
finally:
    print("Execution completed.")


# 3. Modules (Importing built-in modules)
import math
import random

print("\n--- 3. Modules ---")
print("Square root of 25:", math.sqrt(25))
print("Random number (1-10):", random.randint(1, 10))


# 4. OOP Concepts (Class, Object, Inheritance, Encapsulation)
print("\n--- 4. OOP Concepts ---")
class Person:
    def __init__(self, name):
        self.name = name  # Attribute

    def greet(self):
        return f"Hi, I am {self.name}."

class Student(Person):  # Inheritance
    def __init__(self, name, course):
        super().__init__(name)
        self.__course = course  # Private attribute (Encapsulation)

    def get_details(self):
        return f"{self.greet()} Studying {self.__course}."

s1 = Student("Arun", "Python")
print(s1.get_details())


# 5. Iterators (iter() and next())
print("\n--- 5. Iterators ---")
nums = [10, 20, 30]
it = iter(nums)
print("First item:", next(it))
print("Second item:", next(it))


# 6. Generators (Using yield)
print("\n--- 6. Generators ---")
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1

for num in count_up_to(3):
    print("Generated:", num)


# 7. Closures (Inner function remembering outer variable)
print("\n--- 7. Closures ---")
def multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply

double = multiplier(2)
print("Double of 5:", double(5))


# 8. Decorators (Modifying a function's behavior)
print("\n--- 8. Decorators ---")
def my_decorator(func):
    def wrapper():
        print("Before function runs")
        func()
        print("After function runs")
    return wrapper

@my_decorator
def say_hello():
    print("Hello World!")

say_hello()


# Day 16

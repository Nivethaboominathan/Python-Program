# 1. Variables and Data Types
name = "Arun"           # str (String)
age = 22                # int (Integer)
height = 5.8            # float (Decimal)
is_student = True       # bool (Boolean)

print("--- Variables & Data Types ---")
print(name, type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))


# 2. Operators
a = 10
b = 3
print("\n--- Operators ---")
print("Addition:", a + b)
print("Division:", a / b)
print("Modulus (Remainder):", a % b)
print("Comparison (a > b):", a > b)
print("Logical (AND):", (a > 5) and (b < 5))


# 3. Strings
greeting = "hello python"
print("\n--- Strings ---")
print("Uppercase:", greeting.upper())
print("Replace:", greeting.replace("python", "world"))
print("Slicing (first 5 letters):", greeting[0:5])


# 4. List (Ordered, Mutable / Changeable)
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")     # Adding an item
fruits[1] = "mango"         # Modifying an item
print("\n--- List ---")
print("Fruits List:", fruits)


# 5. Tuple (Ordered, Immutable / Cannot be changed)
coordinates = (10, 20, 30)
print("\n--- Tuple ---")
print("Coordinates Tuple:", coordinates)
print("First item:", coordinates[0])


# 6. Set (Unordered, Unique items only - removes duplicates)
numbers = {1, 2, 3, 3, 4, 2}
numbers.add(5)
print("\n--- Set ---")
print("Unique Numbers Set:", numbers)


# 7. Dictionary (Key-Value pairs)
student = {
    "name": "Arun",
    "age": 22,
    "course": "Python"
}
student["grade"] = "A"      # Adding a new key-value pair
print("\n--- Dictionary ---")
print("Student Dictionary:", student)
print("Student Name:", student["name"])

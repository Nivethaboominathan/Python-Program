
# 1. Conditional Statements (if, elif, else)
marks = 82
print("--- Conditional Statements ---")
if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
else:
    print("Grade: B")


# 2. Loops (for loop and while loop)
print("\n--- For Loop ---")
colors = ["red", "green", "blue"]
for color in colors:
    print("Color:", color)

print("\n--- While Loop ---")
count = 1
while count <= 3:
    print("Count:", count)
    count += 1


# 3. Functions (def, parameters, return)
print("\n--- Functions ---")
def greet_user(name, course="Python"):
    return f"Hello {name}, welcome to {course}!"

message = greet_user("Arun")
print(message)


# 4. Comprehensions (List & Dictionary Comprehensions)
print("\n--- Comprehensions ---")
numbers = [1, 2, 3, 4, 5]

# List Comprehension: squares of even numbers
even_squares = [n ** 2 for n in numbers if n % 2 == 0]
print("Even Squares List:", even_squares)

# Dictionary Comprehension: number and its cube
cubes_dict = {n: n ** 3 for n in numbers}
print("Cubes Dictionary:", cubes_dict)


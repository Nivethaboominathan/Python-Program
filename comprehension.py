# List comprehension
numbers = [1, 2, 3, 4, 5]
squares = [n ** 2 for n in numbers]
print(squares)

# comprehension with if condition
numbers = [10, 15, 22, 33, 40]
evens = [n for n in numbers if n % 2 == 0]
print(evens)

# comprehension with if-else condition
numbers = [1, 2, 3, 4]
labels = ["Even" if n % 2 == 0 else "Odd" for n in numbers]
print(labels)


#comprehension along with dictionary
names = ["anu", "nithish", "kanmani"]
name_lengths = {name: len(name) for name in names}
print(name_lengths)

#comprehension along with set
nums = [1, 2, 2, 3, 4, 4, 5]
# Automatically removes duplicates
unique_squares = {n ** 2 for n in nums}
print(unique_squares)




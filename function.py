# basic funstion without paramtere
def greet():
    print("Hyy! Welcome")


greet()


# function with parameter
def greet(name):
    print("Hyy", name, "!")


greet(name="kanmani")


# function with parameter and argument
def calculate_area(length, breadth):
    area = length * breadth
    return area


b = calculate_area(30, 5)
print(b)


# function with default parameter
def greet(name, greeting="welcome!"):
    return f"{name} {greeting}"


print(greet("kanmani"))


# conditional logic with functions
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


print(check_even_odd(16))
print(check_even_odd(7))


# function with list
def get_large_numbers(numbers):
    result = []
    for num in numbers:
        if num > 20:
            result.append(num)
    return result


nums = [10, 25, 8, 42, 15, 30]
print(get_large_numbers(nums))


# using *args and **kwargs gives unlimited addition of arguments
def add_all(*numbers):
    return sum(numbers)


print(add_all(10, 20, 30))


# with **kwargs
def record(**details):
    for key, value in details.items():
        print(f"{key}:{value}")


record(Name="anu", course="python", age=26)


# combining function,loop, and list
def get_even_number(numbers):
    new_list = []
    i = 0
    while i < len(numbers):
        if numbers[i] % 2 == 0:
            new_list.append(numbers[i])
        i += 1
    return new_list


b = get_even_number([1, 2, 3, 4, 5, 6, 7])
print(b)


# counting vowels
def count_vowels(text):
    vowels = "aeiou"
    i = 0
    count = 0
    while i < len(text):
        if text[i].lower() in vowels:
            count += 1
        i += 1
    return count


print(count_vowels("python programming"))


# find the maximum with user defined functions
def find_max(num):
    if not num:
        return None
    maximum = num[0]
    i = 0
    while i < len(num):
        if num[i] > maximum:
            maximum = num[i]
        i += 1
    return maximum


b = find_max([90, 45, 73, 101, 34])
print(b)


# reverse a string
def rev_text(text):
    new_text = ""
    i = 0
    while i < len(text):
        new_text = text[i] + new_text
        i += 1
    return new_text


print(rev_text("python"))


# simplest way
def reverse_text(text):
    return text[::-1]


print(reverse_text("programming"))


# removing duplicates
def unique_items(items):
    result = []
    i = 0
    while i < len(items):
        if items[i] not in result:
            result.append(items[i])
        i += 1
    return result


b = unique_items([4, 5, 6, 7, 4, 5, 6, 7])
print(b)

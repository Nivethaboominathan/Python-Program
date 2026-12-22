# basic funstion without paramtere
def greet():
    print("Hyy! Welcome")
greet()

#function with parameter
def greet(name):
    print("Hyy",name,"!")
greet(name='kanmani')

#function with parameter and argument
def calculate_area(length,breadth):
    area=length*breadth
    return area
b=calculate_area(30,5)
print(b)

#function with default parameter
def greet(name,greeting="welcome!"):
        return(f"{name} {greeting}")

print(greet("kanmani"))

#conditional logic with functions 
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even_odd(16))
print(check_even_odd(7))

#function with list
def get_large_numbers(numbers):
    result = []
    for num in numbers:
        if num > 20:
            result.append(num)
    return result

nums = [10, 25, 8, 42, 15, 30]
print(get_large_numbers(nums))



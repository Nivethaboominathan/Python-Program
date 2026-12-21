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
b=calculate_area(30*5)
print(b)
#creating class and object
class Car:
    brand = "Toyota"
my_car = Car()
print(my_car.brand)

#constructor and method
class Student:
    def __init__(self, name, marks):
        self.name = name     
        self.marks = marks

    def display(self):       
        print(f"Student: {self.name}, Marks: {self.marks}")

s1 = Student("Anu", 88)
s2 = Student("Nithish", 92)

s1.display()
s2.display()

#Inheritance(reusable of code)
# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

class Dog(Animal):
    def bark(self):
        print(f"{self.name} says Woof!")
d = Dog("Buddy")
d.eat() 
d.bark()  

#polymorphism (same method name and different function)
class Bird:
    def sound(self):
        print("Chirp chirp")

class Cat:
    def sound(self):
        print("Meow")

# Same loop calls .sound() on different object types
for animal in [Bird(), Cat()]:
    animal.sound()




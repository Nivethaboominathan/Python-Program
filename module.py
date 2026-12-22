#math module
import math
print(math.sqrt(64))        # Square root -> 8.0
print(math.pow(2, 3))       # 2 to the power of 3 -> 8.0
print(math.factorial(5))    # 5 * 4 * 3 * 2 * 1 -> 120
print(math.ceil(4.2))       # Rounds UP -> 5
print(math.floor(4.8))      # Rounds DOWN -> 4
print(math.pi)              # 3.141592653589793


#random module
import random
print(random.random())          
print(random.randint(1, 10))   
print(random.randrange(0, 20, 2)) 
names = ["Anu", "Nithish", "Kanmani", "Nixx"]
print(random.choice(names))    
print(random.sample(names, 2)) 
random.shuffle(names)           
print(names)

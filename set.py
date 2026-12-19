num={1,2,3,"apple","banana"}
print(num)
#print the elements of set

#accessing the elment through index can be done by using "in" keyword or by using for loop

num.add("cherry")
print(num)
# adding the element in the existing set

num.remove(3)
print(num)
#removing the element in set

num.discard("plum")
print(num)
# remove the element from set and also if the element is not in list it doesnt retuern any error


num.copy()
print(num)
# copy the element of above list

#set operations
set_a={1,2,3}
set_b={3,4,5}
print(set_a|set_b)
print(set_a & set_b)
print(set_a-set_b)
print(set_a^set_b)
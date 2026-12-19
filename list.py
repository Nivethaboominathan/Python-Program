fruits=["apple","orange","mango"]
print(fruits)
# print fruits in list

print(len(fruits))
# to find lenght of the list

fruits.insert(1,"pine apple")
print(fruits)
# insert elements with reference to index
#Methods that change the list in place (.append(), .insert(), .extend(), .remove(), .sort(), .reverse(), .clear()) always return None in Python so you know the original list was modified rather than copied.


fruits.extend(["cherry","plum"])
print(fruits)
# to add multiple items from another list

print(fruits.count("apple"))
# to count the number of times it exist

print(fruits.index("cherry"))
#represent the index of cherry

fruits.remove("plum")
print(fruits)
# remove the respective element from the list and also it remove the value

print(fruits.pop())
# remove the index , if no index given last elemnt get deleted and return the popped element

fruits.sort()
print(fruits)
# sort the elemnets in ascending order

fruits.reverse()
print(fruits)
# sort the element in descending order

fruits.copy()
print(fruits)
# copy the element in the list

fruits.clear()
print(fruits)
# clear the elements in the list


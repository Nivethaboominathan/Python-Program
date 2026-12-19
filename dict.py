student={
    "name":"kanmani",
    "dept":"cse",
    "reg_no":6272,
    "ph_no":93945
}
print(student)
#print the elements in dictionary

#accessing the elements in dictionary
print("name:",student["name"])
print("dept:",student.get("dept"))
# safe way to acces the element because if it not present it doesnot return any error

#adding amd updating the elements
student["city"]="chennai"
student["age"]=22
print(student)

#remove the element in dictionary
student.pop("ph_no")
print(student)

#viewing keys,values,items
print("keys:",list(student.keys()))
print("values:",list(student.values()))
print("items:",list(student.items()))

#accessing through loops
for key,value in student.items():
    print(student)

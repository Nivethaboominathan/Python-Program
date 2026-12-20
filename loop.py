fruits=["apple","banana","cherry","mango"]
for i in fruits:
    print("fruit:",fruits)
# accessing elements through loop

for i in range(3):
    print(fruits)

for i in range(3):
    print("count",fruits)

for i in range(2):
    print(fruits[i])


for fruit in fruits:
    print(fruit)
    if fruit == "banana":
        break

#accessing through while loop
i=1
while i<=5:
    print(i)
    i+=1

fruits=["apple","banana","cherry","mango"]
i=0
while i<len(fruits):
    print(fruits[i])
    i+=1

fruits=["apple","banana","cherry","mango"]
i=0
while i<=2:
    print(fruits)
    i+=1

#to print an element in reverse order
fruits=["apple","banana","Grapes","papaya"]
i=-1
while i>=-len(fruits):
    print(fruits[i])
    i-=1

#to reverse the list and store
fruits=["apple","banana","Grapes","papaya"]
i=-1
rev_list=[]


while i>=-len(fruits):
    rev_list.append(fruits[i])
    i-=1

print(rev_list)

#find the greater number and store in list

num=[10,25,8,42,15,30]
b=[]
i=0

while i<len(num):
   if (num[i]>=20):
        b.append(num[i])
   i+=1

print(b)
    
#conditional statement
num=-5
if(num>0):
    print("postive")
elif(num==0):
    print("zero")
else:
    print("negative")

#ticket price calculator
age=int(input("Enter the age:"))
if(age<5):
    print("Free tickets")

elif (age>=5 and age<17):
    print("Ticket price: ₹100")

elif(age>=17 and age<59):
    print( "Ticket price: ₹200")

else:
    print("Senior discount ticket: ₹120")
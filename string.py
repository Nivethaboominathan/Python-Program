my_text="Hello World!"
print(my_text)


a=my_text.lower()  
print(a)
#converts words into lower case

a=my_text.upper()  
print(a)
#converts words into upper case

b=my_text.title() 
print(b)
#makes first letter of each word capital

b=my_text.capitalize()  
print(b)
#converst the 1st letter as capital

b=my_text.strip() 
print(b)
# create the space and other white spaces and new lines

c=my_text.lstrip()  
print(c)
#remove the space in left side

c=my_text.rstrip()  
print(c)
 #remove the space in right side

d=my_text.count("o") 
print(d)
#give the count of letter o

e=my_text.startswith("H") 
print(e)
#returns true if the word starts with H

f=my_text.endswith("!")  
print(f)
 # returs true if the word end with !

f=my_text.isdigit()  
print(f)
 # returns true if the word contains only digit

f=my_text.isalpha()
print(f)
 # returns to if the word only contains alphabets


f=my_text.isalnum()  
print(f)
#retuns true if the word conains alphanumerics
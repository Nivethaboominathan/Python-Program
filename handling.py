#writing to a file
with open("notes.txt", "w") as file:
    file.write("Hello Python!\n")
    file.write("Learning file handling.")
print("File written successfully.")

#Reading to entire file
with open("notes.txt", "r") as file:
    content = file.read()
    print(content)

# Read line by line
with open("notes.txt", "r") as file:
    for line in file:
        print(line.strip())
        
# Append a new line
with open("notes.txt", "a") as file:
    file.write("\nAdding a third line.")
    
#exceptional handling
try:
    result = 25 / 0
    print(result)
except ZeroDivisionError:
    print("Error: You cannot divide by zero.")

names = ["Anu", "Nithish", "Kanmani"]

#handling with list
try:
    print(names[5])
except IndexError:
    print("Error: That index does not exist in the list.")
    
#handling exception with while loop
while True:
    try:
        num = int(input("Enter a valid integer: "))
        print(f"Thank you! You entered: {num}")
        break  # Exit loop only when input is valid
    except ValueError:
        print("Invalid input! Please enter digits only.")
        
#try,except,finally
try:
    number = int(input("Enter a number to divide 100 by: "))
    result = 100 / number
    print("Result:", result)
except Exception as e:
    print("An error occurred:", e)
finally:
    print("Program execution completed.")




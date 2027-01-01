print("Hello World!")
name = "Alice"
age = 25
snake_case_variable = "This is a snake case variable"

# numbers 

a = 29
b = 23.93


#Strings
string = "My name is Jaspreet"
first_name = "Jaspreet"
last_name = "Kaur"
full_name = first_name + " " + last_name

long_dash = "-" * 15
print(full_name)
print(long_dash)
len(long_dash)


#boolean
is_logged_in = True

is_true = True

age = 16
can_vote = age >= 18


#logical Operators 
age = 25 
has_license = True

#And - Both must be true 
can_drive = age >= 16 and has_license
print(can_drive)


#or 
#not both must be true, only one must be true


score = 10 
score = score + 5
score += 5


# F Strings 
name = "Jaspreet"
age = 21
print(f"My name is {name} and I am {age} years old.")

#methods of Strings 
name = "Jaspreet"
name.upper()
name.lower()
name.title()


#Finding and Replacing in Strings
name = "Jaspreet"
name.find("Jas") #returns the index of the first occurrence of the substring
name.replace("Jaspreet", "Alice") #replaces all occurrences of the first string with the second string
name.split(" ") #splits the string into a list of substrings based on the specified delimiter



#conditional Statements 
#if-elif-else chain
temp = 31
if temp > 30:
    print("Its very Hot!")
elif temp > 25:
    print("its Hot!")
else:
    print("It's a nice weather!")

#MULTIPLE CONDITIONS

age = 20 
has_license = True
if age >= 16 and has_license:
    output = "You can drive!"
else:
    output = "You cannot drive!"
print(output)


#Loops

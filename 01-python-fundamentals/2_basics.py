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
for i in range(5):
    print(i)

for i in range(0, 10, 2):
    print(i)



#Data Structures  - Lists, Dictionaries, Tuples, Sets


#1. List - store multiple values in a single variable, ordered, mutable, allows duplicates and can get data using index 

age = 25
has_license = False
my_list = ["Alice", 25, age, True, has_license]
name = my_list[0]
age = my_list[1]
has_license = my_list[-1]

print(name)
print(age)
print(has_license)

my_list[0] = "Dave"
my_list.append("Alice")
print(my_list)
my_list.remove("Alice")
print(my_list)
my_list.insert(1, "Alice")
print(my_list)


#Dictionaries  - Key value pairs to retrieve data
person = {
    "name": "Alice",
    "age": 25,
    "has_license": True
}

print(person["name"])
print(person["age"])
print(person["has_license"])

person["name"] = "Dave"
print(person)

person["city"] = "New York"
print(person)

del person["age"]
print(person)

#Tuples - ordered, immutable, allows duplicates, can get data using index
my_tuple = ("Alice", 25, True)
print(my_tuple)
print(my_tuple[0])
print(my_tuple[1])
print(my_tuple[2])


#Sets - unordered, mutable, no duplicates, cannot get data using index

empty_set = set()

numbers = {1, 2, 3, 4, 5}
print(numbers)

fruits = set(["apple", "banana", "cherry"])
print(fruits)

scores = {90, 85, 92, 88, 95, 90}
unique_score = set(scores)
print(unique_score)



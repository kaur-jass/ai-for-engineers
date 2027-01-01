#Functions in Python with parameters and return values

def greet(name):
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


def farewell(name):
    """Return a farewell message for the given name."""
    print(f"Goodbye, {name}!")
    pass # use pass to indicate that the function does not return anything


greeting = greet("Alice")
print(greeting)
farewell("Alice")

def check_weather(temperature):
    """Check if the temperature is suitable for outdoor activities."""
    if temperature > 30:
        return "It's too hot outside!"
    elif temperature < 10:
        return "It's too cold outside!"
    else:
        return "The weather is perfect for outdoor activities!"

print(check_weather(35))
print(check_weather(5))
print(check_weather(20))

#Making programs dynamic with parameters and default values
def greet(first_name, last_name = "Doe"):
    """Return a greeting for the given first and last name."""
    return f"Hello, {first_name} {last_name}!"

print(greet("Jaspreet", "Kaur"))


def calculate_total(price, tax_rate = 0.05):
    """Calculate the total price including tax."""
    total = price + (price * tax_rate)
    print(f"The total price including tax is: ${total:.2f}")

calculate_total(100)


#Global and Local Variables
global_variable = "I am a global variable"
def my_function():  
    local_variable = "I am a local variable"
    print(global_variable)  # Accessing global variable
    print(local_variable)   # Accessing local variable

my_function()
global_variable = "I am a modified global variable"
my_function()  # Calling the function again to see the effect of the modified global variable




def calculate_total(price, discount):
    """Calculate the discounted price based on a global discount variable."""
    #default_values
    tax_rate = 0.08
    discount = 10

    #calculation 
    tax = price * tax_rate
    discounted_price = price - discount

    print(f"Original Price: ${price:.2f}")
    print(f"Discounted Price: ${discounted_price:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Discount: ${discount:.2f}")

calculate_total(price = 10, discount = 20)




def simple_func():
    numbers = [1, 2, 3, 4, 5]
    first_number = numbers[0]  # Accessing the first element of the list
    last_number = numbers[-1]  # Accessing the last element of the list
    return first_number, last_number  # Returning multiple values as a tuple

first, last = simple_func()
print(f"First number: {first}, Last number: {last}")
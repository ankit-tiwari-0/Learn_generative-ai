#Function is a block of code that is designed to perform a specific task. Functions allow you to encapsulate code into reusable blocks,
#  making your code more organized and easier to maintain. In Python, functions are defined using the `def` keyword, followed by the function 
# name and parentheses.You can also pass parameters to functions and return values from them.

# Here's a basic example of a function in Python:

def print_values():
        for i in range(5):
            print(i)
print_values()

# Function Parameters and Arguments
# Parameters: Variables mentioned when defining a function.
# Arguments: Actual values passed when calling a function.
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(result)  # Output: 8

#Return Multiple Values A Python function can return multiple values. Python returns these multiple values as a tuple.

def get_coordinates():
    x = 10
    y = 20
    return x, y

coordinates = get_coordinates()
print(coordinates)  # Output: (10, 20)

# Type Hints IS a feature in Python that allows you to indicate the expected data types of function parameters and return values.
#  Type hints can improve code readability and help with static analysis, but they are not enforced at runtime.

def greet(name: str) -> str:
    return f"Hello, {name}!"
print(greet("Alice"))  # Output: Hello, Alice!

# Lambda Functions are small anonymous functions defined using the `lambda` keyword.
#  They can take any number of arguments but can only have one expression.
#  Lambda functions are often used for short, throwaway functions.

# Here's an example of a lambda function that adds two numbers:
add = lambda x, y: x + y
result = add(5, 3)
print(result)  # Output: 8

# Sometimes we do not know how many arguments a function will receive. Python provides *args for this purpose.
# *args allows you to pass a variable number of non-keyword arguments to a function.
#*args accepts multiple positional arguments.
#Inside the function, args is available as a tuple.

def calculate_total(*expenses):

    total = sum(expenses)

    return total

print(calculate_total(100, 200, 300))

# **kwargs allows you to pass a variable number of keyword arguments to a function.
# Inside the function, kwargs is available as a dictionary.

#**kwargs allows us to pass multiple named arguments. Inside the function, kwargs is available as a dictionary.

def display_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")    

        return kwargs
total = display_info(name="Alice", age=30, city="New York")

print(total)  # Output: None (since the function doesn't return anything)

# Docstring are special strings used to document Python code. They provide a convenient way to associate documentation with functions, classes, and modules.
# Docstrings are enclosed in triple quotes (""" or ''') and are placed immediately after the definition of a function, class, or module.
#  They can be accessed using the `__doc__` attribute.

def greet(name):
    """
    This function takes a name as input and returns a greeting message.
    
    Parameters:
    name (str): The name of the person to greet.
    
    Returns:
    str: A greeting message.
    """
    return f"Hello, {name}!"

print(greet.__doc__)  # Output: This function takes a name as input and returns a greeting message.

greeting_message = greet("Alice")
print(greeting_message)  # Output: Hello, Alice!

def add(a, b):
    """
    This function adds two numbers.
    
    Parameters:
        a: First number
        b: Second number

    Returns:
        Sum of two numbers
    """
    return a + b

print(add(5, 3))
print(add.__doc__)



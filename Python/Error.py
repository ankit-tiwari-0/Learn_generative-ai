# Error Handling in Python 
# Error handling is a mechanism to handle runtime errors in a program. It allows the program to continue executing even when an error occurs, instead of crashing.
# In Python, error handling is done using try-except blocks. The code that may raise an error is placed inside the try block, and the code to handle the error is placed inside the except block.

# Example of error handling in Python: ZEroDivisionError
try:
    # Code that may raise an error
    result = 10 / 0
except ZeroDivisionError:
    # Code to handle the error
    print("Error: Division by zero is not allowed.")
    result = None

#IndexError occurs when trying to access an index that is out of range for a list or other sequence types.
try:    
    
    my_list = [1, 2, 3]
    print(my_list[5])  # This will raise an IndexError
except IndexError:
    print("Error: Index out of range.")
    result = None

 #KeyError occurs when trying to access a key that does not exist in a dictionary.
try:    
    
    my_dict = {"a": 1, "b": 2}
    print(my_dict["c"])  # This will raise a KeyError
except KeyError:
    print("Error: Key not found in dictionary.")
    result = None

 #ValueError: occurs when a function receives an argument of the right type but an inappropriate value.
try:    
    
    num = int("abc")  # This will raise a ValueError
except ValueError:
    print("Error: Invalid value provided.")
    result = None



 # Exception is a base class for all built-in exceptions in Python. It is used to catch any exception that is not specifically handled by other except blocks.
try:
    # Code that may raise an error
    result = 10 / 0
except Exception as e:
    # Code to handle the error
    print(f"An error occurred: {e}")
    result = None

#Traceback is a report that provides information about the sequence of function calls that led to an error. It helps in debugging by showing where the error occurred in the code.  

#explaining the traceback of an error:
try:
    # Code that may raise an error
    result = 10 / 0

except Exception as e:
    # Code to handle the error
    print(f"An error occurred: {e}")
    result = None

# try-except is a block of code that allows you to handle exceptions that may occur during the execution of your program. The code inside the try block is executed, and if an exception occurs, the code inside the except block is executed instead of crashing the program.  

try:
    # Code that may raise an error
    result = 10 / 0
except Exception as e:
    # Code to handle the error
    print(f"An error occurred: {e}")
    result = None

# Exception as e is a way to capture the exception object and store it in a variable (in this case, e). This allows you to access information about the exception, such as its type and message, which can be useful for debugging and logging purposes.    
try:

    result = 10 / 0

except Exception as e:

    print("Something went wrong:", e)

    result = None

 # Finally block is a block of code that is executed after the try and except blocks, regardless of whether an exception occurred or not. It is typically used for cleanup actions, such as closing files or releasing resources.
try:
    # Code that may raise an error
    result = 10 / 0   
finally:
    # Code that is always executed
    print("Cleanup actions go here.")


#raise statement is used to explicitly raise an exception in Python. It allows you to create custom error messages and control the flow of your program when certain conditions are met.
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

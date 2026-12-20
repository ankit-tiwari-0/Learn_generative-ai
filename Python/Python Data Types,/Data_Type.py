##A variable is a name used to store or refer to a value in a program.

# In Python, variables are created when you assign a value to them.
revenue = 1000
expenses = 500
profit = revenue - expenses

print("Revenue:", revenue)
print("Expenses:", expenses)
print("Profit:", profit)

# Data types in Python

#int: Integer data type represents whole numbers without decimal points.
age = 25
print("Age:", age)

#float: Float data type represents numbers with decimal points.
temperature = 36.5
print("Temperature:", temperature)

#str: String data type represents a sequence of characters enclosed in single or double quotes.
name = "John Doe"       
print("Name:", name)

#bool: Boolean data type represents either True or False.
is_student = True
print("Is Student:", is_student)    

#list: List data type represents an ordered collection of items enclosed in square brackets.
fruits = ["apple", "banana", "cherry",5]
print("Fruits:", fruits)

#dict: Dictionary data type represents a collection of key-value pairs enclosed in curly braces.like objects in JavaScript.
person = {"name": "John", "age": 25, "is_student": True}
print("Person:", person)

#tuple: Tuple data type represents an ordered collection of items enclosed in parentheses. Tuples are immutable, meaning their values cannot be changed after creation.
coordinates = (10, 20)
print("Coordinates:", coordinates)

#set: Set data type represents an unordered collection of unique items enclosed in curly braces. Sets do not allow duplicate values.
unique_numbers = {1, 2, 3, 4, 5}
print("Unique Numbers:", unique_numbers)

#bytes: Bytes data type represents a sequence of bytes, which are immutable and can be used to store binary data.
data = b"Hello, World!"

print("Data:", data)

#bytearray: Bytearray data type represents a mutable sequence of bytes, which can be modified after creation.
mutable_data = bytearray(b"Hello, World!")
print("Mutable Data:", mutable_data)

#None: None data type represents the absence of a value or a null value.
result = None
print("Result:", result)

#complex: Complex data type represents complex numbers with a real and imaginary part.
complex_number = 2 + 3j
print("Complex Number:", complex_number)

#frozenset: Frozenset data type represents an immutable version of a set, which means its values cannot be changed after creation.
immutable_numbers = frozenset({1, 2, 3, 4, 5})
print("Immutable Numbers:", immutable_numbers)

#range: Range data type represents a sequence of numbers generated within a specified range. It is commonly used in loops and iterations.
number_range = range(1, 6)  
print("Number Range:", list(number_range))

#byte: Byte data type represents a single byte value, which can be used to store binary data.
single_byte = bytes([65])   
print("Single Byte:", single_byte)

#memoryview: Memoryview data type represents a view of the memory of an object, allowing for efficient manipulation of binary data without copying it.
data = bytearray(b"Hello, World!")
mv = memoryview(data)
print("Memory View:", mv)

#NoneType: NoneType data type represents the type of the None value, which indicates the absence of a value or a null value.
none_value = None
print("None Value:", none_value)
print("None Type:", type(none_value))

#Python is dynamically typed , Python is a dynamically typed language. It means we do not need to declare the data type of a variable beforehand.

revenue = 50

revenue = "Fifty"

print(type(revenue))



###############################################
#len() function: The len() function is used to determine the length of a data structure, such as a string, list, tuple, or dictionary. It returns the number of elements or characters in the given object.

name = "John Doe"
print("Length of name:", len(name))  # Output: 8

numbers = [1, 2, 3, 4, 5]
print("Length of numbers:", len(numbers))  # Output: 5

coordinates = (10, 20, 30)
print("Length of coordinates:", len(coordinates))  # Output: 3

person = {"name": "Alice", "age": 30, "city": "New York"}
print("Length of person:", len(person))  # Output: 3





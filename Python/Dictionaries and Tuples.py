#Dictionaries is a collection of key-value pairs. Each key is unique and maps to a value.
#  Dictionaries are mutable, meaning you can change their content without changing their identity.

# Creating a dictionary
my_dict = {
    "name": "John",
    "age": 30,
    "city": "New York"
}

# Accessing values in a dictionary
print(my_dict["name"])  # Output: John
print(my_dict["age"])   # Output: 30
print(my_dict["city"])  # Output: New York

print(my_dict)

# Adding a new key-value pair
my_dict["country"] = "USA"
print(my_dict)

# Updating an existing key-value pair
my_dict["age"] = 31
print(my_dict)

# Removing a key-value pair
del my_dict["city"]
print(my_dict)

# Checking if a key exists in the dictionary
if "name" in my_dict:
    print("Name exists in the dictionary.")

if "city" in my_dict:
    print("City exists in the dictionary.")
else:
    print("City does not exist in the dictionary.")

if "country" in my_dict:
    print("Country exists in the dictionary.")
else:
    print("Country does not exist in the dictionary.")

# Iterating through a dictionary
for key, value in my_dict.items():
    print(f"{key}: {value}")

# Nested dictionaries
nested_dict = {
    "person1": {
        "name": "Alice",
        "age": 25
    },
    "person2": {
        "name": "Bob",
        "age": 28
    }
}

# Accessing values in a nested dictionary
print(nested_dict["person1"]["name"])  # Output: Alice
print(nested_dict["person1"]["age"])   # Output: 25
print(nested_dict["person2"]["name"])  # Output: Bob
print(nested_dict["person2"]["age"])   # Output: 28

#items() method returns a view object that displays a list of a dictionary's key-value tuple pairs.
for key, value in nested_dict.items():
    print(f"{key}: {value}")
    for sub_key, sub_value in value.items():
        print(f"  {sub_key}: {sub_value}")         
print("over")

# Continue Statement is used to skip the current iteration of a loop and move on to the next iteration. When the continue statement is encountered, the rest of the code inside the loop for that particular iteration is skipped, and the loop proceeds to the next iteration.  
for i in range(10):
    if i == 5:
        continue
    print(i)

#-----------------------------------------------------------------------------------------------------------------


# Tuples are immutable, meaning you cannot change their content after creation.
# Tuples are ordered and allow duplicate values.

# Creating a tuple
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple)

# Accessing elements in a tuple
print(my_tuple[0])  # Output: 1
print(my_tuple[1])  # Output: 2
print(my_tuple[-1]) # Output: 5

# Slicing a tuple
print(my_tuple[1:4])  # Output: (2, 3, 4)
print(my_tuple[:3])   # Output: (1, 2, 3)
print(my_tuple[3:])   # Output: (4, 5)

# Tuples are immutable
# my_tuple[0] = 10  # This will raise an error

# Length of a tuple
print(len(my_tuple))  # Output: 5

# Counting occurrences of an element in a tuple
print(my_tuple.count(3))  # Output: 1

# Finding the index of an element in a tuple
print(my_tuple.index(3))  # Output: 2

# Converting a list to a tuple
my_list = [1, 2, 3, 4, 5]
my_tuple = tuple(my_list)
print(my_tuple)

# Converting a tuple to a list
my_list = list(my_tuple)
print(my_list)



#Tuple Unpacking is a feature in Python that allows you to assign the elements of a tuple (or any iterable) to multiple variables in a single statement. This can make your code cleaner and more readable.
# Here's how tuple unpacking works:

purple = (20, 25, 33)  # A tuple with three elements
a, b, c = purple  # Unpacking the tuple into variables a, b, and c
print(a)  # Output: 20
print(b)  # Output: 25
print(c)  # Output: 33


#Mixing Two Tuples is possible by concatenating them using the + operator. 
# This creates a new tuple that contains the elements of both tuples in the order they were combined.

# Here's an example:
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
mixed_tuple = tuple1 + tuple2
print(mixed_tuple)  # Output: (1, 2, 3, 4, 5, 6)

# Division Operators is used to perform division operations in Python. There are two types of division operators: the standard division operator (/) and the floor division operator (//).
# 1. Standard Division (/): This operator performs floating-point division and returns a float result.
# Example:  
print(10 / 3)  # Output: 3.3333333333333335

# 2. Floor Division (//): This operator performs integer division and returns an integer result.
# Example:  
print(10 // 3)  # Output: 3


#-----------------------------------------------------------------------------------------------------------------

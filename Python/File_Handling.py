#File handling in python creates a file, writes data to it, reads data from it, and deletes the file.

# Create a new file
file = open("example.txt", "w")  # Open a file in write mode
file.write("Hello, this is an example file.\n")  # Write data to the file
file.write("This file is created using Python's file handling capabilities.\n")
file.close()  # Close the file

# Read data from the file
file = open("example.txt", "r")  # Open the file in read mode   
data = file.read()  # Read the entire file
file.close()  # Close the file
print(data)  # Print the data to the console

# Append data to the file
file = open("example.txt", "a")  # Open the file in append mode 
file.write("Appending new data to the file.\n")  # Append data to the file
file.close()  # Close the file

# Read the updated data from the file
file = open("example.txt", "r")  # Open the file in read mode
data = file.read()  # Read the entire file
file.close()  # Close the file
print(data)  # Print the data to the console

# # x create a new file and write data to it
# file = open("new_example.txt", "x")  # Open a new file in exclusive creation mode
# file.write("This is a new example file created using exclusive creation mode.\n")  #Write data to the new file
# file.close()  # Close the file


# # Delete the file
# import os  # Import the os module to handle file operations
# os.remove("new_example.txt")  # Delete the new_example.txt file
# print("File deleted successfully.")  # Print a confirmation message



# Mode	Purpose	  If file exists
# "r"	Read	   Opens the file
# "w"	Write	   Overwrites content
# "a"	Append	   Adds content
# "x"	Exclusive  creation	Raises an error

# context management

with open("example.txt", "a") as f:
    f.write("hhhhhh.\n")
    f.write("hhhhhh.\n")
    f.write("hhhhhh.\n")


#For Loop use to iterate over a sequence (such as a list, tuple, or string) and execute a block of code for each element in the sequence.
#The basic syntax for a for loop is:
#for variable in sequence:
#    # code to be executed for each element

# Example:
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)


revenue = [1000, 2000, 3000, 4000, 5000]

for amount in revenue:
    print("Revenue amount:", amount)


#You can also use the range() function to generate a sequence of numbers and iterate over them using a for loop. The range() function takes three arguments: start, stop, and step. 
# The start argument specifies the starting value of the sequence (inclusive), the stop argument specifies the ending value of the sequence (exclusive), and the step argument specifies the increment between each value in the sequence.
# Example:
for i in range(1, 6):
    print("Number:", i)



for k in range(0, 10, 2):
    print("Even Number:", k)



#   While Loop used to execute a block of code repeatedly as long as a specified condition is true. The basic syntax for a while loop is:
#   while condition:
#       # code to be executed while the condition is true
#for vs while loop: The main difference between a for loop and a while loop is that a for loop is used when you know the number of iterations in advance, 
# while a while loop is used when you want to repeat a block of code until a certain condition is met.

# Example:
count = 0
while count < 5:
    print("Count:", count)
    count += 1  # Increment the count by 1      


#16. Calculating profit margin using a For Loop

revenue = [1000, 2000, 3000, 4000, 5000]
cost = [500, 1000, 1500, 2000, 2500]

for i in range(len(revenue)):
    profit = revenue[i] - cost[i]
    print(f"Revenue: {revenue[i]}, Cost: {cost[i]}, Profit: {profit}")
    profit_margin = (profit / revenue[i]) * 100
    print(f"Revenue: {revenue[i]}, Cost: {cost[i]}, Profit Margin: {profit_margin:.2f}%")


#What is an f-string?
# An f-string is a string literal that allows you to embed expressions inside string literals,
#  using a special syntax that starts with the letter 'f' or 'F'. 
# The expressions are evaluated at runtime and their values are inserted into the string.

name = "John"
age = 30
# Using an f-string to format the output
print(f"My name is {name} and I am {age} years old.")


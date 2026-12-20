#A list is used to store multiple values inside a single variable.
# Lists are ordered, changeable, and allow duplicate values.
# Lists are defined using square brackets [].   

reversed_list = [1, 2, 3, 4, 5]
print("Original List:", reversed_list)

#List indexing starts from 0. You can access individual elements of a list using their index.
print("First Element:", reversed_list[0])  # Accessing the first element
print("Second Element:", reversed_list[1])  # Accessing the second element
print("Last Element:", reversed_list[-1])  # Accessing the last element using negative indexing
print("List after modification:", reversed_list)

#You can modify elements of a list by assigning a new value to a specific index.
reversed_list[2] = 10  # Changing the third element to 10
print("List after changing the third element:", reversed_list)
print("List after before adding an element:", reversed_list)

#You can add elements to a list using the append() method, which adds an element to the end of the list.
reversed_list.append(6)  # Adding 6 to the end of the list
print("List after adding 6:", reversed_list)

#You can remove elements from a list using the remove() method, which removes the first occurrence of a specified value.
removed_element = 10
reversed_list.remove(removed_element)  # Removing the first occurrence of 10
print("List after removing 10:", reversed_list)
print("Removed element:", removed_element)

#You can also use the pop() method to remove an element at a specific index. If no index is specified, it removes the last element.
removed_element = reversed_list.pop(1)  # Removing the element at index 1
print("List after popping the element at index 1:", reversed_list)

#You can use the len() function to get the number of elements in a list.
list_length = len(reversed_list)
print("Length of the list:", list_length)

#You can use the sort() method to sort the elements of a list in ascending order.
reversed_list.sort()  # Sorting the list in ascending order'
print("List after sorting in ascending order:", reversed_list)

#You can use the reverse() method to reverse the order of elements in a list.
reversed_list.reverse()  # Reversing the order of elements in the list
print("List after reversing:", reversed_list)

#You can use the index() method to find the index of the first occurrence of a specified value in a list.
index_of_element = reversed_list.index(4)  # Finding the index of the first occurrence of 4
print("Index of the first occurrence of 4:-", index_of_element)

#You can use the count() method to count the number of occurrences of a specified value in a list.
count_of_element = reversed_list.count(4)  # Counting the occurrences of 4  
print("Count of occurrences of 4:-", count_of_element)

#You can use the extend() method to add multiple elements from another list (or any iterable) to the end of the current list.
additional_elements = [7, 8, 9]
reversed_list.extend(additional_elements)  # Adding multiple elements to the list
print("List after extending with additional elements:", reversed_list)

#You can use the clear() method to remove all elements from a list, making it empty.

# reversed_list.clear()  # Clearing all elements from the list    
# print("List after clearing all elements:", reversed_list)





#List slicing allows you to extract a portion of a list by specifying a range of indices. The syntax for slicing is list[start:end], where start is the index of the first element to include, and end is the index of the first element to exclude.
sliced_list = reversed_list[1:4]  # Slicing from index 1 to index 4 (excluding index 4)
print("Sliced List (from index 1 to 4):", sliced_list)  

print("List after slicing:", reversed_list)  # The original list remains unchanged  
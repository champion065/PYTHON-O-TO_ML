# Python Tuples

# A Tuple in Python is a built-in data structure used to store multiple 
# items in a single variable. Tuples are ordered, meaning their elements
#  maintain the same sequence in which they are inserted, and they allow 
# duplicate values. Unlike lists, tuples are immutable, which means their
#  elements cannot be modified, added, or removed after creation. Tuples 
# are created using round brackets (), and they can store different data
#  types such as integers, strings, floats, and Boolean values. We can 
# access tuple elements using indexing and slicing, use methods like 
# count() and index(), check whether an element exists using the in operator, 
# and iterate through tuple elements using loops. Tuples are useful when we
#  want to store fixed data that should not be changed, such as coordinates,
#  days of the week, or student records. A tuple containing only one element must 
# include a comma, for example (10,), otherwise Python will treat it as a normal 
# value.



# ==========================================
# PYTHON TUPLES - COMPLETE TUTORIAL
# ==========================================

# 1. Creating a Tuple
my_tuple = (10, 20, 30, 40, 50)
print("Original Tuple:", my_tuple)

# 2. Tuple with Different Data Types
mixed_tuple = (10, "Hamza", 3.14, True)
print("Mixed Tuple:", mixed_tuple)

# 3. Creating a Tuple Without Parentheses
another_tuple = 10, 20, 30
print("Tuple Without Parentheses:", another_tuple)

# 4. Creating a Single Element Tuple
single_tuple = (10,)
print("Single Element Tuple:", single_tuple)

# 5. Accessing Tuple Elements
print("First Element:", my_tuple[0])
print("Last Element:", my_tuple[-1])

# 6. Tuple Slicing
print("First Three Elements:", my_tuple[0:3])
print("Elements from Index 2:", my_tuple[2:])
print("Tuple in Reverse:", my_tuple[::-1])

# 7. Finding Tuple Length
print("Tuple Length:", len(my_tuple))

# 8. Checking Element Existence
print("Is 30 Present?", 30 in my_tuple)
print("Is 100 Present?", 100 in my_tuple)

# 9. Tuple Count Method
numbers = (10, 20, 10, 30, 10, 40)
print("Count of 10:", numbers.count(10))

# 10. Tuple Index Method
print("Index of 30:", numbers.index(30))

# 11. Iterating Through a Tuple
print("\nTuple Elements:")
for item in my_tuple:
    print(item)

# 12. Tuple with Range
range_tuple = tuple(range(1, 11))
print("Range Tuple:", range_tuple)

# 13. Tuple Concatenation
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
combined_tuple = tuple1 + tuple2
print("Concatenated Tuple:", combined_tuple)

# 14. Tuple Repetition
repeated_tuple = (1, 2) * 3
print("Repeated Tuple:", repeated_tuple)

# 15. Tuple Unpacking
student = ("Hamza", 21, "BSCS")
name, age, degree = student
print("Student Name:", name)
print("Student Age:", age)
print("Student Degree:", degree)

# 16. Extended Tuple Unpacking
values = (10, 20, 30, 40, 50)
first, *middle, last = values
print("First:", first)
print("Middle:", middle)
print("Last:", last)

# 17. Converting List into Tuple
my_list = [10, 20, 30, 40]
converted_tuple = tuple(my_list)
print("List to Tuple:", converted_tuple)

# 18. Converting Tuple into List
converted_list = list(my_tuple)
print("Tuple to List:", converted_list)

# 19. Sorting a Tuple
unsorted_tuple = (50, 10, 40, 20, 30)
sorted_tuple = tuple(sorted(unsorted_tuple))
print("Sorted Tuple:", sorted_tuple)

# 20. Finding Maximum and Minimum
print("Maximum Value:", max(my_tuple))
print("Minimum Value:", min(my_tuple))

# 21. Finding Sum
print("Sum of Tuple:", sum(my_tuple))

# 22. Nested Tuples
nested_tuple = ((1, 2), (3, 4), (5, 6))
print("Nested Tuple:", nested_tuple)
print("Access Nested Element:", nested_tuple[1][0])

# 23. Loop Through Nested Tuple
for row in nested_tuple:
    for value in row:
        print(value, end=" ")
    print()

# 24. Tuple Comparison
print("Tuple Comparison:", (1, 2, 3) == (1, 2, 3))

# 25. Tuple Immutability
# The following operation causes a TypeError:
# my_tuple[0] = 100

# 26. Updating a Tuple Using List Conversion
temp_list = list(my_tuple)
temp_list[0] = 100
updated_tuple = tuple(temp_list)
print("Updated Tuple:", updated_tuple)

# 27. Deleting an Entire Tuple
temporary_tuple = (1, 2, 3)
del temporary_tuple
print("Temporary Tuple Deleted Successfully")

# 28. Checking Tuple Type
print("Data Type:", type(my_tuple))

# 29. Tuple Methods
print("Available Tuple Methods:")
print("count() and index()")

# ==========================================
# END OF PYTHON TUPLES TUTORIAL
# ==========================================

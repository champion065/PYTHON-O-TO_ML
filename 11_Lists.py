
# Python Lists
# A Python List is a built-in data structure used 
# to store multiple items in a single variable. Lists are ordered, changeable
# (mutable), and allow duplicate values. A list can contain different data 
# types, such as integers, strings, floats, and Boolean values. Lists are 
# created using square brackets [], and each item is separated by a comma.
# Python uses indexing to access list elements, starting from index 0. We can 
# also use negative indexing to access elements from the end of a list. List
# slicing allows us to access a specific range of elements. We can modify, add,
# and remove items using methods such as append(), insert(), extend(), remove(),
# pop(), and clear(). Other useful operations include sort(), reverse(), copy(),
# len(), and checking membership with in.
# Lists are very useful when we need to store and manage collections of data.


# 1. Creating a List

my_list = ["Apple", "Banana", "Mango", "Orange"]

print("Original List:", my_list)


# 2. List with Different Data Types

mixed_list = ["Hamza", 20, 3.14, True]

print("Mixed List:", mixed_list)


# 3. Accessing List Items (Indexing)

fruits = ["Apple", "Banana", "Mango", "Orange"]

print("First Item:", fruits[0])
print("Second Item:", fruits[1])
print("Last Item:", fruits[-1])


# 4. List Slicing

print("First Two Items:", fruits[0:2])
print("Items from Index 1:", fruits[1:])
print("Items Before Index 3:", fruits[:3])


# 5. Modifying List Items

fruits[1] = "Grapes"

print("Modified List:", fruits)


# 6. Adding Items to a List

fruits.append("Pineapple")

fruits.insert(1, "Cherry")

fruits.extend(["Peach", "Watermelon"])

print("List After Adding Items:", fruits)


# 7. Removing Items from a List

fruits.remove("Cherry")

fruits.pop()

del fruits[0]

print("List After Removing Items:", fruits)


# 8. List Length

print("Total Items:", len(fruits))


# 9. Checking Items in a List

print("Is Mango in List?", "Mango" in fruits)

print("Is Banana in List?", "Banana" not in fruits)


# 10. Sorting a List

numbers = [50, 10, 40, 20, 30]

numbers.sort()

print("Ascending Order:", numbers)

numbers.sort(reverse=True)

print("Descending Order:", numbers)


# 11. Reversing a List

numbers.reverse()

print("Reversed List:", numbers)


# 12. Copying a List

copied_list = numbers.copy()

print("Copied List:", copied_list)


# 13. Counting Items

numbers = [10, 20, 10, 30, 10, 40]

print("Count of 10:", numbers.count(10))


# 14. Finding the Index of an Item

print("Index of 30:", numbers.index(30))


# 15. Clearing a List

test_list = [1, 2, 3, 4, 5]

test_list.clear()

print("Cleared List:", test_list)


# 16. Looping Through a List

students = ["Hamza", "Bilal", "Ali", "Usman"]

for student in students:
    print("Student Name:", student)


# 17. List Comprehension

squares = [x**2 for x in range(1, 6)]

print("Squares:", squares)


# 18. Finding Maximum and Minimum Values

marks = [75, 90, 65, 88, 95]

print("Maximum Marks:", max(marks))

print("Minimum Marks:", min(marks))

print("Total Marks:", sum(marks))


# 19. Nested Lists

students_marks = [
    ["Hamza", 90],
    ["Ali", 85],
    ["Bilal", 95]
]

print("Hamza Marks:", students_marks[0][1])


# 20. Combining Two Lists

list1 = [1, 2, 3]

list2 = [4, 5, 6]

combined_list = list1 + list2

print("Combined List:", combined_list)
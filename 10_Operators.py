# Python Operators 
# Python operators are special symbols or keywords used to perform operations
# on variables and values. They help us perform mathematical calculations, 
# compare values, assign values, check logical conditions, and work with objects.
# Python has seven main types of operators: Arithmetic Operators are used for mathematical 
# calculations such as addition (+), subtraction (-), multiplication (*), division (/),
# floor division (//), modulus (%), and exponentiation (**). Assignment Operators are used 
# to assign or update variable values, such as (=, +=, -=, *=, /=, //=, %= and **=). Comparison Operators
# compare two values and return either True or False, such as equal (==), not equal (!=), greater than (>), 
# less than (<), greater than or equal to (>=), and less than or equal to (<=). Logical Operators combine
# conditions using and, or, and not. Identity Operators check whether two variables refer to the same object
# using is and is not. Membership Operators check whether a value exists in a sequence using 
# in and not in. Finally, Bitwise Operators perform operations on binary bits using (&, |, ^, ~, <<, >>).


# ==========================================
# 1. ARITHMETIC OPERATORS
# ==========================================

a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)


# ==========================================
# 2. ASSIGNMENT OPERATORS
# ==========================================

x = 10

x += 5
print("Add and Assign:", x)

x -= 3
print("Subtract and Assign:", x)

x *= 2
print("Multiply and Assign:", x)

x /= 2
print("Divide and Assign:", x)

x //= 2
print("Floor Divide and Assign:", x)

x %= 3
print("Modulus and Assign:", x)

x **= 2
print("Power and Assign:", x)


# ==========================================
# 3. COMPARISON OPERATORS
# ==========================================

a = 10
b = 5

print("Equal:", a == b)
print("Not Equal:", a != b)
print("Greater Than:", a > b)
print("Less Than:", a < b)
print("Greater or Equal:", a >= b)
print("Less or Equal:", a <= b)


# ==========================================
# 4. LOGICAL OPERATORS
# ==========================================

age = 20
marks = 75

print("AND:", age >= 18 and marks >= 50)
print("OR:", age >= 18 or marks >= 90)
print("NOT:", not(age >= 18))


# ==========================================
# 5. IDENTITY OPERATORS
# ==========================================

list1 = [1, 2, 3]
list2 = list1
list3 = [1, 2, 3]

print("IS:", list1 is list2)
print("IS NOT:", list1 is not list3)


# ==========================================
# 6. MEMBERSHIP OPERATORS
# ==========================================

fruits = ["Apple", "Banana", "Mango"]

print("IN:", "Apple" in fruits)
print("NOT IN:", "Orange" not in fruits)


# ==========================================
# 7. BITWISE OPERATORS
# ==========================================

a = 10
b = 3

print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Bitwise NOT:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)
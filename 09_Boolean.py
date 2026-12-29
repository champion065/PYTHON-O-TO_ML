# Python with Boolean

# Python Boolean (bool)
# 1. Explanation 
# Boolean in Python is a data type that represents one
# of two possible values: True or False. It is mainly 
# used in decision-making, comparisons, and logical operations.
# Boolean values are returned when we compare two values using
# comparison operators such as ==, !=, >, <, >=, and <=. Python
# also provides logical operators such as and, or, and not 
# to combine or reverse Boolean conditions. The bool() 
# function converts other data types into Boolean values. In Python, values like 0, None,
# empty strings, and empty lists are considered False, 
# while most other values are considered True

  
# ==========================================
# 1. PYTHON BOOLEAN
# ==========================================

is_student = True
is_employed = False

print("Is Student:", is_student)
print("Is Employed:", is_employed)

print("Data Type:", type(is_student))


# ==========================================
# 2. BOOLEAN COMPARISON OPERATORS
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
# 3. BOOLEAN LOGICAL OPERATORS
# ==========================================

age = 21
has_id = True

print("AND:", age >= 18 and has_id)
print("OR:", age >= 18 or has_id)
print("NOT:", not has_id)


# ==========================================
# 4. BOOL() FUNCTION
# ==========================================

print("Bool of 1:", bool(1))
print("Bool of 0:", bool(0))
print("Bool of Text:", bool("Python"))
print("Bool of Empty String:", bool(""))
print("Bool of None:", bool(None))
print("Bool of List:", bool([]))


# ==========================================
# 5. BOOLEAN WITH IF ELSE
# ==========================================

marks = 75

if marks >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")


# ==========================================
# 6. BOOLEAN WITH MULTIPLE CONDITIONS
# ==========================================

age = 21
marks = 80

if age >= 18 and marks >= 50:
    print("Eligible for Admission")
else:
    print("Not Eligible")


# ==========================================
# 7. BOOLEAN WITH WHILE LOOP
# ==========================================

count = 1

while count <= 5:
    print("Count:", count)
    count += 1


# ==========================================
# 8. BOOLEAN IN LIST CONDITIONS
# ==========================================

students = ["Hamza", "Ali", "Ahmed"]

print("Hamza Exists:", "Hamza" in students)
print("Usman Exists:", "Usman" in students)


# ==========================================
# 9. IS AND IS NOT OPERATORS
# ==========================================

x = None

print("Is None:", x is None)
print("Is Not None:", x is not None)
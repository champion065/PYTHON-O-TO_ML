# strings Updated

# Python Strings
# 1. Explanation 
# A Python String is a sequence of characters
#  enclosed in single quotes (' '), double quotes (" ") or
#   triple quotes (''' '''). String Slicing is used to extract a 
#   specific part of a string by using indexes, such as text[0:5]. 
#   Modifying Strings means changing or updating string content.
# Since strings are immutable in Python, we cannot directly change 
# their characters, but we can create a new string using methods like replace(). 
# String Concatenation means joining two or more strings using the + operator. 
# String Formatting is used to insert variables into a string using f-strings, 
# such as f"My name is {name}". Escape Characters are special characters used with a backslash
#(\) to perform special functions, such as \n for a new line and \t for a tab space.
#String Methods are built-in Python functions used to perform different operations on strings,
#such as upper(), lower(), strip(), replace(), capitalize() and split().
                                                                                                


# ==========================================
# 1. PYTHON STRING
# ==========================================

name = "Hamza"
university = 'Superior University'

print("String:", name)
print("University:", university)


# ==========================================
# 2. PYTHON STRING SLICING
# ==========================================

text = "Python Programming"

print("First 6 Characters:", text[0:6])
print("Programming:", text[7:18])
print("Starting Characters:", text[:6])
print("Ending Characters:", text[7:])
print("Reverse String:", text[::-1])


# ==========================================
# 3. MODIFYING STRINGS
# ==========================================

text = "I love Java"

new_text = text.replace("Java", "Python")

print("Modified String:", new_text)


# ==========================================
# 4. STRING CONCATENATION
# ==========================================

first_name = "Hamza"
last_name = "Akram"

full_name = first_name + " " + last_name

print("Full Name:", full_name)


# ==========================================
# 5. STRING FORMATTING
# ==========================================

name = "Hamza"
age = 21
skill = "Python"

print(f"My name is {name}")
print(f"My age is {age}")
print(f"I am learning {skill}")


# ==========================================
# 6. ESCAPE CHARACTERS
# ==========================================

print("Hello\nWorld")          # New Line
print("Hello\tWorld")          # Tab Space
print("I am \"Hamza\"")        # Double Quotes
print("Python\\Programming")   # Backslash
print('It\'s Python')          # Single Quote


# ==========================================
# 7. PYTHON STRING METHODS
# ==========================================

text = "  hello python programming  "

print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Capitalize:", text.capitalize())
print("Title:", text.title())
print("Strip:", text.strip())
print("Replace:", text.replace("python", "Java"))
print("Split:", text.split())
print("Find:", text.find("python"))
print("Count:", text.count("o"))
print("Starts With:", text.startswith("  hello"))
print("Ends With:", text.endswith("  "))

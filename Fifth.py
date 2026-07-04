#Explain the term “function” in Python
#A function in Python is a named, reusable block of code designed to perform a specific task. 
# It can accept parameters (inputs), process them, and return a result (output).
# Functions help reduce code repetition, improve readability, simplify testing, and make programs easier to maintain.
# Functions can be either built-in or user-defined, and they can also be imported from modules to promote code reusability, 
# readability, and better program organization. #
# Example Of A Function Below:

def greet_user(name): #This function greets each user and accepts (name) as its parameter.
    return f"Hello, {name}! Welcome to Futa" #This is the instruction executed for every name entered.
print(greet_user("Anjola")) #This takes the parameter as input and prints the corresponding instruction.

#Explain string slicing with the syntax: [start:stop:step]
#String slicing is used to extract and manipulate parts of a string.
# - Start: This specifies the starting index for the slicing operation. By default, the starting index is 0.
# - Stop: This indicates where the string slicing ends.
# - Step:  This specifies how many characters to move during each step of the slicing operation. A negative step moves backward through the string.
#) Given:  s = "Python Programming" Write slices to obtain: - "Python", - "Programming", - Every second character,
# The string in reverse
str_value = "Python Programming"
print("First word:", str_value[0:6])
print("Second word:", str_value[7:19])
print("Every Second Character:", str_value[::2])
print("The String in Reverse:", str_value[::-1])

# Write a program segment of your choice to demonstrate the use of import math (math.pi)
import math
def circle_area(radius):
    return math.pi * radius ** 2
r = 5
print(f"math.pi = {math.pi}")
print(f"Area of a circle with radius {r}: {circle_area(r)}")
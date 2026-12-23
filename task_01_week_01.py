Habiba_Noor_Task_)1

# --------------------------------------------------------------
# Exercise 1: Predict the output
# --------------------------------------------------------------

1) print(7/2) = 3.5
2) print(7//2) = 3
3) print("7"+"2") = 72
4) print(type(7.0)) = float
5) print(2+3*4**2) = 50
6) print(bool("0") = true


# --------------------------------------------------------------
# Exercise 2: Find and Fix teh bug
# --------------------------------------------------------------

Name= input("Name:")
print("Hello" , name)  ------- Name

age= input("your age: ") ---------- int(input("your age: ")
print("your age next year:" , your age + 1)

print("Done) ------- "Dome"

# --------------------------------------------------------------
# Exercise 3 : Bill Splitter
# --------------------------------------------------------------

Total_Bill= int(input("Your total Bill?"))
Total_Friends= int(input("How many Friends are paying?"))
Share_per_person = Total_Bill // Total_Friends
print(Share_per_person)
Rupees_left = Total_Bill % Total_Friends
print(Rupees_left)

# ==============================================================
# PART B: TASKS
# ==============================================================

# --------------------------------------------------------------
# Task 1: Variables and Data Types
#
# Create four variables about yourself:
#   - your name   (string)
#   - your age    (integer)
#   - your height in metres (float)
#   - whether you are a student (boolean)
#
# Print each value along with its data type using type().
# Add at least one comment explaining your code.
#
# Example output:
#   Ali <class 'str'>
#   22 <class 'int'>
#   1.75 <class 'float'>
#   True <class 'bool'>
# --------------------------------------------------------------

name=input("what is your name?")   #asked for input from user
age=int(input("what is your age?"))
height_in_meters=float(input("what is your height in meters?"))    # asked for input and saved it in float format
Student=(input("are you a student?"))

print("-"*30)
print("My name is:", name , (type(name)))
print("my age is:", age , type(age))
print("my height is:", height_in_meters  , type(height_in_meters))
print("i am a student:", Student , (type(Student)))
print("-"*30)


# --------------------------------------------------------------
# Task 2: Temperature Converter (Input and Typecasting)
#
# Ask the user to enter a temperature in Celsius.
# Convert the input to a float, then calculate and print the
# temperature in Fahrenheit and in Kelvin.
#
#   Fahrenheit = (Celsius * 9 / 5) + 32
#   Kelvin     = Celsius + 273.15
#
# Example output:
#   Enter temperature in Celsius: 37
#   Fahrenheit: 98.6
#   Kelvin: 310.15
# --------------------------------------------------------------

Celsius = float(input("Whats is teh temp in celsius?"))
Fahrenheit = (Celsius * 9 / 5) + 32
Kelvin     = Celsius + 273.15
print(Celsius)
print(Fahrenheit)
print(Kelvin)


# --------------------------------------------------------------
# Task 3: Simple Calculator (Arithmetic Operators)
#
# Ask the user to enter two numbers and convert them to floats.
# Print the result of each of these operations:
#   addition, subtraction, multiplication, division,
#   floor division, modulus and exponent (power)
#
# Example output:
#   Enter first number: 17
#   Enter second number: 5
#   Addition: 22.0
#   Subtraction: 12.0
#   Multiplication: 85.0
#   Division: 3.4
#   Floor division: 3.0
#   Modulus: 2.0
#   Power: 1419857.0
# --------------------------------------------------------------

first_no = float(input("Whats is the first number?"))
second_no = float(input("Whats is the second number?"))
Addition = first_no + second_no
Subtraction = first_no - second_no
Multiplication = first_no * second_no
Division = first_no / second_no
floor_division = first_no // second_no
Modulus = first_no%second_no
Power = first_no**second_no

print(Addition)
print(Subtraction)
print(Multiplication)
print(Division)
print(floor_division)
print(Modulus)
print(Power)



# --------------------------------------------------------------
# Task 4: Savings Tracker (Assignment Operators)
#
# Start with a variable: savings = 1000
# Then update it step by step using assignment operators
# (+=, -=, *=), printing the new value after each step:
#   1. You receive 500 as a gift          (use +=)
#   2. You spend 300 on books             (use -=)
#   3. Your savings double by year end    (use *=)
#
# Example output:
#   Starting savings: 1000
#   After gift: 1500
#   After buying books: 1200
#   After doubling: 2400
# --------------------------------------------------------------

Savings = 1000
After_gift = Savings + 500
After_buying_books = After_gift - 300
After_doubling = After_buying_books * 2
print(Savings)
print(After_gift)
print(After_buying_books)
print(After_doubling)

# --------------------------------------------------------------
# Task 5: Scholarship Check (Comparison and Logical Operators)
#
# A student qualifies for a scholarship if:
#   - their marks are 80 or more, AND
#   - their attendance is 75% or more
#
# Ask the user for their marks and attendance (convert both to
# integers). Then print True or False for each check below.
# Do not use if statements; use comparison and logical
# operators only.
#
# Example output:
#   Enter your marks: 85
#   Enter your attendance percentage: 70
#   Marks 80 or more: True
#   Attendance 75% or more: False
#   Qualifies for scholarship: False
# --------------------------------------------------------------

marks=int(input("what is your marks?"))
attendence=int(input("what is your attendence?"))
req_marks=(bool(marks>=80))
req_attendence=bool(attendence >=75)
print(req_marks)
print(req_attendence)
Qualify_for_scholarship = (marks >= 80) and (attendence >= 75)
print(Qualify_for_scholarship)

# ==============================================================
# Before you submit, check that:
#   [ ] Your name is written at the top of this file
#   [ ] The file is saved as yourname_task_01.py
#   [ ] The whole file runs without errors
#   [ ] Your output matches the examples
# ==============================================================

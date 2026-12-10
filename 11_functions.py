# A function is a named, reusable piece of code that performs a particular task.
# Functions can take input parameters, perform operations, and return a result. They help organize code, make it more readable, and allow for code reuse.

def square(number):
    return number * number

# this can be used whenever and wherever you want to calculate the square of a number without rewriting the logic each time.

print(square(5))
print(square(10))
print(square(7))

#defining the function does not run it
# the would only "create" the function, but it won't execute it until you call it.

def say_hello():
    print("Hello!")

say_hello()

#a function can do more than print 

def count_to_five():
    for number in range(1, 6):
        print(number)

count_to_five()


#functions can take input
#functions can take parameters, which are values you pass into the function to customize its behavior.

def greet():
    print("Hello!")


#if we want Hello Aarav!
# Hello Riya!
# Hello Kabir!
# we could create: 

def greet_aarav():
    print("Hello Aarav!")

def greet_riya():
    print("Hello Riya!")

def greet_kabir():
    print("Hello Kabir!")

# but this is terrible design

def greet(name):
    print("Hello", name)

greet("Aarav")

#a function can accept more than one parameter; they can have any number of parameters, separated by commas.
def add_numbers(num1, num2):
    return num1 + num2

add_numbers(5, 10)  # returns 15

#can be combined with user input
def greet(name):
    print("Hello", name)

name = input("Enter your name: ")
greet(name)

#a function can return a value, which can be stored in a variable or used in further calculations.
def multiply(num1, num2):
    return num1 * num2 #can be printed too

result = multiply(5, 10)

# a function can return anything, doesnt necessarily need to be a number or string, it can be a list, dictionary, or even another function.
def get_greeting(name):
    return "Hello " + name

def is_even(number):
    return number % 2 == 0

# return ends a function, so any code after a return statement will not be executed.
def test():
    print("Hello")
    return 10
    print("Goodbye")

#a calculator without function 
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

#with functions 
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", add(a, b))
print("Subtraction:", subtract(a, b))
print("Multiplication:", multiply(a, b))

#properly
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


print("Simple Calculator")
print("-----------------")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nChoose an operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Enter your choice (1-4): ")

if choice == "1":
    result = add(num1, num2)
    print("Result:", result)

elif choice == "2":
    result = subtract(num1, num2)
    print("Result:", result)

elif choice == "3":
    result = multiply(num1, num2)
    print("Result:", result)

elif choice == "4":
    if num2 == 0:
        print("Cannot divide by zero.")
    else:
        result = divide(num1, num2)
        print("Result:", result)

else:
    print("Invalid choice.")


#functions calling other functions
def square(number):
    return number * number

def double(number):
    return number * 2

result = double(square(5))
print(result)


#this gives an error
def calculate():
    number = 10

calculate()

print(number)

#SCOPE: p


#name variable is local to greet function
def greet():
    name = "Aarav"
    print(name)

#A variable created inside a function is usually called a local variable.
def calculate_area():
    length = 10
    width = 5
    area = length * width
    print(area)


# Different Functions Can Have Variables with the Same Name. But they're local to different functions
def first():
    number = 10
    print(number)

def second():
    number = 50
    print(number)

first()
second()

#A variable created outside functions is often called a global variable.
name = "Aarav"

def greet():
    print("Hello", name)

#prefer this
def greet(name):
    print("Hello", name)


#a function should ideally have one clear responsibility
def process_student():
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))

    if marks >= 90:
        grade = "A+"
    elif marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    else:
        grade = "C"

    print("Student:", name)
    print("Grade:", grade)


#breaking it into smaller functions
def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    else:
        return "C"

def display_student(name, grade):
    print("Student:", name)
    print("Grade:", grade)

name = input("Enter name: ")
marks = int(input("Enter marks: "))
grade = get_grade(marks)
display_student(name, grade)

#DEBUGGING: Debugging means finding and fixing problems in a program.
#THREE important types of errors
# Syntax errors
if age >= 18
    print("Adult")

# Runtime errors
# The code may be syntactically correct.
# Python understands it.
# The program starts running.
# But something goes wrong while the program is running.

number = int(input("Enter a number: "))

#another
# The syntax is perfectly valid.
# But mathematically, dividing by zero isn't allowed.

number = 10
result = number / 0

# Logic errors
#A logic error happens when the program runs but produces the wrong result.
# Python doesn't complain.
# There is nothing syntactically wrong.
# There is no runtime problem.
# But the output is wrong.

number = 10

if number % 2 == 1:
    print("Even")
else:
    print("Odd")


#reading a traceback
def divide(a, b):
    return a / b
x = 10
y = 0
result = divide(x, y)
print(result)

#name error example
# name = "Aarav"
# print(nam)

#type error example
age = 13
print("Age: " + age)

#value error if user enters alphabets
age = int(input("Enter your age: "))


# Now imagine building a student management program that:
# - Accepts details of multiple students.
# - Stores their names and marks.
# - Calculates their percentage.
# - Assigns grades.
# - Displays individual results.
# - Finds the student with the highest marks.
# - Calculates the class average.
# If we write all of this in one long block, the code can become difficult to understand.

# We might accidentally repeat calculations, mix up variables, or make changes in one place that break another part of the program.

# Instead, we should first think about the different jobs our program needs to perform.

# For example:
# 1. Get student information.
# 2. Calculate the percentage.
# 3. Decide the grade.
# 4. Display the result.
# 5. Calculate the class average.
# Each of these jobs can become a separate function.

# This gives us two important advantages:

# First, organization: We can understand what each part of the program does without reading the entire program.

# Second, reusability: If we need to calculate a percentage for 20 students, we can call the same function 20 times instead of writing the calculation repeatedly.

# The central idea is:
# A large problem becomes easier to solve when we divide it into smaller problems.
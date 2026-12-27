#A module is a file containing Python code that we can use in another Python program.

#instead of writing our own function
def square_root(number):
    return number ** 0.5

print(square_root(25))

#we can use an already provided module
import math

print(math.sqrt(25))

#library: A collection of reusable code, usually containing multiple modules or packages.

#simplest way to import a module
import math

result = math.sqrt(64)
print(result)

#particular function can also be imported 
from math import sqrt

print(sqrt(81))


#giving a module an alias
import math as m

print(m.sqrt(100))
print(m.pi)


#RANDOM module
import random

#The randint() function generates a random integer between two specified numbers.
#both starting and ending numbers are included

import random
number = random.randint(1, 6)
print(number)


#choice function 
import random
fruits = ["Apple", "Banana", "Mango", "Orange"]
selected_fruit = random.choice(fruits)
print(selected_fruit)


#we can use choice with strings too
import random

name = "PYTHON"
letter = random.choice(name)
print(letter)

#what if we want to randomly rearrange an entire list?

import random

numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(numbers)


#The shuffle() function modifies the original list.
import random

fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Before shuffling:", fruits)
random.shuffle(fruits)
print("After shuffling:", fruits)


import random

students = [
    "Aarav",
    "Priya",
    "Kabir",
    "Meera",
    "Rohan",
    "Ananya",
    "Ishaan",
    "Diya"
]

selected_students = random.sample(students, 3)

print(selected_students)
#It returns a new list containing randomly selected elements.
#The selected elements are unique by position, meaning the same element cannot be selected twice.


#all four in one program
import random

numbers = [10, 20, 30, 40, 50]

# Generate a random integer
print(random.randint(1, 100))

# Select one random element
print(random.choice(numbers))

# Select three unique elements
print(random.sample(numbers, 3))

# Shuffle the original list
random.shuffle(numbers)

print(numbers)

#TIME MODULE
import time

print(time.time())

# Computers need a standard way to represent time.
# One commonly used approach is to count the number of seconds that have passed since a particular starting point.
# This starting point is called the Unix Epoch.
# The Unix Epoch began on:
# 1 January 1970, 00:00:00 UTC.
# The time.time() function returns the number of seconds that have passed since this starting point.


print("Hello")
print("How are you?")
print("Welcome to Python!")

#if we want to instroduce a delay between messages
import time

print("Hello")
time.sleep(2)
print("How are you?")
time.sleep(2)
print("Welcome to Python!")

#decimal values can also be used
import time

print("Starting...")
time.sleep(0.5)
print("Half a second has passed.")
time.sleep(1.5)
print("Another one and a half seconds have passed.")

#creating a countdown timer
import time

for number in range(5, 0, -1):
    print(number)
    time.sleep(1)

print("Go!")

#creating a simple loading infromation
import time

for i in range(3):
    print("Loading.")
    time.sleep(0.5)

    print("Loading..")
    time.sleep(0.5)

    print("Loading...")
    time.sleep(0.5)

print("Completed!")

# perf_counter() is intended for measuring the time difference between two moments.
import time

start = time.perf_counter()

print("Program is running...")

time.sleep(2)

print("Program completed!")

end = time.perf_counter()

elapsed = end - start

print("Time taken:", elapsed, "seconds")

#measuring time taken by a loop
import time

start = time.perf_counter()

total = 0

for number in range(1, 1000001):
    total = total + number

end = time.perf_counter()

print("Sum:", total)
print("Time taken:", end - start, "seconds")


#MATH MODULE
import math

number = float(input("Enter a number: "))

result = math.sqrt(number)

print("Square root:", result)

#math.sqrt() does not calculate the real square root of a negative number.
math.sqrt(-25) #produces value error

#handle this using conditions
import math

number = float(input("Enter a number: "))

if number >= 0:
    result = math.sqrt(number)
    print("Square root:", result)
else:
    print("Square root of a negative number is not supported by math.sqrt().")


#ceil and floor functions
import math

print(math.ceil(4.1))
print(math.ceil(4.5))
print(math.ceil(4.9))
print(math.ceil(7.01))

import math

print(math.floor(4.1))
print(math.floor(4.5))
print(math.floor(4.9))
print(math.floor(7.99))


import math

number = 5.7

print("Round:", round(number))
print("Ceil:", math.ceil(number))
print("Floor:", math.floor(number))


#circumference of a circle
import math

radius = 7

circumference = 2 * math.pi * radius

print("Circumference:", circumference)

#exercise to calculate area of circle


#power function
import math

print(math.pow(2, 3))
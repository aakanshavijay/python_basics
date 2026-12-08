#STRINGS
# S string is a sequence of characters used to represent text.
# In Python, strings are written inside quotation marks.
# Both single and double quotation marks can create strings.

a = "Hello"
b = 'Hello'

print(a)
print(b)


#inside quatation, python treates the number as a string
a = 13
b = "13"

print(type(a))
print(type(b))

#this distinction matters because Python handles numbers and text differently.
print(13 + 5) #addition
print("13" + "5") #concatination


#concatination
first_name = "Aarav"
last_name = "Sharma"

full_name = first_name + " " + last_name
print(full_name)


# python doesn't concatinate string and an integer, so we need to use type conversion
age = 13
print("I am " + str(age) + " years old.")


# some applications of text processsing
# Search engines: Processing what people search for.
# Social media: Analysing posts and comments.
# Chatbots: Examining user messages.
# Spam detection: Looking for patterns in emails.
# Sentiment analysis: Estimating whether a review expresses positive, negative, or neutral feelings.
# Data cleaning: Fixing inconsistent names, descriptions, and other text fields.


# indexing
# An index is the position of an item in a sequence.
# in python, indexing starts from 0 
# last index = length of string - 1

word = "PYTHON"
print(word[0])
#negative indexing from right starts from -1

# accessing out of bound index raises an index error

#slicing
# Slicing retrieves a portion of a string.
# basic syntax
# string[start:stop]
word = "PYTHON"

print(word[0:3])
# Python includes the starting position but excludes the stopping position.


#if we want to start from the beginning, leave the starting index blank
word = "PYTHON"
print(word[:3])


#if we want everything from a particular position until the end, leave the stopping index blank
word = "PYTHON"
print(word[2:])

#slicing with a step
numbers = "0123456789"

print(numbers[0:10:1])
print(numbers[0:10:2])
print(numbers[0:10:3])

#reversing a string 
name = "AARAV"
reversed_name = name[::-1]

print(reversed_name)


#palindrome check
word = input("Enter a word: ")

if word == word[::-1]:
    print("It is a palindrome!")
else:
    print("It is not a palindrome.")


#string methods

message = "hello"

print(message.upper())
print(message.lower())


name = "    Aarav    "
print(name.strip())


sentence = "I like cats."
new_sentence = sentence.replace("cats", "dogs")
print(new_sentence)

#can remove punctuation with this also
message = "Hello!!!"
clean_message = message.replace("!", "")
print(clean_message)

#remove spaces similarly
text = "P y t h o n"
clean_text = text.replace(" ", "")
print(clean_text)

# maximum number of replacements
text = "apple apple apple"
print(text.replace("apple", "orange", 1))

#split
sentence = "Python is fun"
words = sentence.split()
print(words)
print(len(words)) #counting number of words

#splitting on a seperator
data = "apple,banana,mango"
fruits = data.split(",")
print(fruits)

#If split() breaks a string into pieces, join() can bring those pieces back together.
words = ["Python", "is", "fun"]
sentence = " ".join(words) #any other seperator can also be used
print(sentence)

#combining them together
sentence = "Python    is     fun"
words = sentence.split()
clean_sentence = " ".join(words)
print(clean_sentence)

#find
sentence = "Python is fun"
print(sentence.find("is"))

sentence = "I love Python programming"
print(sentence.find("Python"))

# multiple instances
text = "banana"

print(text.find("a"))
print(text.find("a", 2)) #starts searching at index 2


#example exercise: checking for a keyword
message = "I love learning Python"
position = message.find("Python")

if position != -1: #returns -1 if the word is not found
    print("Python was found!")
    print("It starts at index:", position)
else:
    print("Python was not found.")


#find is case sensitive
text = "Python is fun"
position = text.lower().find("python")

print(position)

#index
text = "banana"
print(text.index("n"))


#Both find() and index() can locate text.
# However, there is an important difference:
# - find() returns -1 if the text isn't found.
# - index() raises a ValueError if the text isn't found.


#The len() function returns the number of items in an object.
word = "PYTHON"
print(len(word))

sentence = "Hello World" #also counts spaces
print(len(sentence))


#last index 
word = "COMPUTER"
last_index = len(word) - 1
print(word[last_index])

#use case of len
username = input("Enter a username: ")
if len(username) >= 5:
    print("Username length is valid.")
else:
    print("Username must contain at least 5 characters.")


#We want to know whether the sentence contains "Python"
#one approach
print(sentence.find("Python") != -1)
#or use
print("Python" in sentence)


text = "I love Python"
print("Java" not in text)
print("Python" not in text)


message = input("Enter a message: ")
if "help" in message.lower():
    print("It looks like you need assistance.")
else:
    print("How can I help you?")


#looping through strings
word = "PYTHON"

for character in word:
    print(character)


#count how many times a character appears
word = "banana"
count = 0

for character in word:
    if character == "a":
        count = count + 1

print("Number of a's:", count)


#counting vowels in a string
word = input("Enter a word: ")

vowels = "aeiou"
count = 0

for character in word.lower():
    if character in vowels:
        count = count + 1

print("Number of vowels:", count)


#counting upper case letters
text = "PyTHon Is FUN"

count = 0

for character in text:
    if character.isupper():
        count = count + 1

print("Uppercase characters:", count)


#few other methods
print("A".isupper())
print("a".islower())
print("7".isdigit())
print("B".isalpha())
print(" ".isspace())


#counting digits
text = "My score is 95 and my age is 13"
digit_count = 0

for character in text:
    if character.isdigit():
        digit_count += 1


print("Number of digits:", digit_count)


#looping through words
sentence = "Python is easy to learn"
words = sentence.split()

for word in words:
    print(word)

#count number of words
sentence = "Python is fun"
words = sentence.split()
count = 0

for word in words:
    count += 1

print("Number of words:", count)


#project: word character inspecter

#exercise: find the longest word in a sentence

name = "Aarav"
marks = 95
print("Hello, " + name + "! You scored " + str(marks) + " marks.")

#using f string
print(f"Hello, {name}! You scored {marks} marks.")

#expressions can be put inside the braces
x = 10
y = 20

print(f"The sum of {x} and {y} is {x + y}.")

name = "aarav"
print(f"Welcome, {name.upper()}!")

#newline character
message = "Hello\nWorld"
print(message)

#quotation marks inside the string
print("She said, \"Hello!\"")


#removing all punctuation
text = "Python is fun! Python is fun."
text = text.lower()
punctuation = ".,!?;:"

for character in punctuation:
    text = text.replace(character, "")

words = text.split()
print(words)

#frequency dictionary
text = "apple banana apple"
words = text.split()
print(words)

frequency = {}
for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

print(frequency)


#most common word
frequency = {
    "python": 3,
    "is": 2,
    "fun": 4,
    "easy": 1
}

most_common_word = ""
highest_frequency = 0

for word in frequency:
    if frequency[word] > highest_frequency:
        most_common_word = word
        highest_frequency = frequency[word]

print("Most common word:", most_common_word)
print("Frequency:", highest_frequency)


#mini project: paragraph cleaner
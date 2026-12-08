# The program will:
# 1. Ask the user to enter a sentence.
# 2. Remove whitespace from the beginning and end.
# 3. Convert the sentence to lowercase.
# 4. Count the characters.
# 5. Split the sentence into words.
# 6. Count the words.
# 7. Count the vowels.
# 8. Display the results.

text = input("Enter a sentence: ")

# Remove unnecessary whitespace at the beginning and end.
text = text.strip()

# Convert the text to lowercase.
clean_text = text.lower()

# Count the characters.
character_count = len(clean_text)

# Split the sentence into words.
words = clean_text.split()

# Count the words.
word_count = len(words)

# Count vowels.
vowels = "aeiou"
vowel_count = 0

for character in clean_text:
    if character in vowels:
        vowel_count += 1

# Display the results.
print("Original text:", text)
print("Cleaned text:", clean_text)
print("Character count:", character_count)
print("Word count:", word_count)
print("Vowel count:", vowel_count)
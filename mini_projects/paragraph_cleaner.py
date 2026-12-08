# The program will accept a paragraph and produce a report containing:
# - Character count.
# - Character count excluding spaces.
# - Word count.
# - Sentence count using a simple punctuation-based approximation.
# - Vowel count.
# - Digit count.
# - Uppercase and lowercase letter counts.
# - Most common word.
# - Word-frequency statistics.

paragraph = input("Enter a paragraph: ")

# Step 1: Preserve and clean the text.
clean_text = paragraph.strip().lower()

# Step 2: Remove common punctuation for word analysis.
punctuation = ".,!?;:"

for character in punctuation:
    clean_text = clean_text.replace(character, "")

# Step 3: Split the text into words.
words = clean_text.split()

# Step 4: Calculate character and word counts.
character_count = len(paragraph)
cleaned_character_count = len(clean_text)
word_count = len(words)

# Step 5: Count vowels, digits, and letter cases.
vowels = "aeiou"

vowel_count = 0
digit_count = 0
uppercase_count = 0
lowercase_count = 0

for character in paragraph:
    if character.lower() in vowels:
        vowel_count += 1

    if character.isdigit():
        digit_count += 1

    if character.isupper():
        uppercase_count += 1

    if character.islower():
        lowercase_count += 1

# Step 6: Calculate word frequencies.
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

# Step 7: Find the most common word, if one exists.
if frequency:
    most_common_word = max(frequency, key=frequency.get)
else:
    most_common_word = None

# Step 8: Display the report.
print("\n" + "=" * 35)
print("          PARAGRAPH REPORT")
print("=" * 35)

print(f"Original characters: {character_count}")
print(f"Cleaned characters: {cleaned_character_count}")
print(f"Word count: {word_count}")
print(f"Vowel count: {vowel_count}")
print(f"Digit count: {digit_count}")
print(f"Uppercase letters: {uppercase_count}")
print(f"Lowercase letters: {lowercase_count}")

if most_common_word is not None:
    print(f"Most common word: {most_common_word}")
    print(f"Frequency: {frequency[most_common_word]}")
else:
    print("Most common word: No words found")

print("=" * 35)
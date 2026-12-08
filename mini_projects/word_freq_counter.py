# The program should:
# 1. Clean the text.
# 2. Split it into words.
# 3. Count the frequency of each word.
# 4. Sort the words by frequency.
# 5. Display the five most common words.
# This project introduces sorting as an extension to our earlier concepts.

print("WORD FREQUENCY ANALYSER")
print("-----------------------")

text = input("Enter a paragraph: ")

# Step 1: Normalise the text.
text = text.lower().strip()

# Step 2: Remove common punctuation.
punctuation = ".,!?;:"

for character in punctuation:
    text = text.replace(character, "")

# Step 3: Split into words.
words = text.split()

# Step 4: Count the frequencies.
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

# Step 5: Sort words by frequency.
sorted_words = sorted(
    frequency,
    key=frequency.get,
    reverse=True
)

# Step 6: Select the top five.
top_words = sorted_words[:5]

# Step 7: Display the report.
print("\nTOP WORDS")
print("---------")

if not top_words:
    print("No words found.")
else:
    for word in top_words:
        print(f"{word}: {frequency[word]}")
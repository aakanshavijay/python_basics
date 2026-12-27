# PROJECT: TYPING SPEED TEST
# The program measures how fast and how accurately the user can type.
#
# The program should:
# 1. Keep a list of practice sentences.
# 2. Randomly pick 3 different sentences for the test.
# 3. Show a countdown, display a sentence and start a timer.
# 4. Stop the timer when the user presses Enter.
# 5. Calculate the time taken, words per minute (WPM) and accuracy.
# 6. Remember the words that were typed wrongly.
# 7. Print a final report with the best and average speed.
#
# Words per minute = number of words typed / time taken in minutes
# Accuracy         = correct words / total words in the sentence * 100
#
# Concepts used:
# random  -> sample()
# time    -> perf_counter(), sleep()
# math    -> floor()
# functions, loops, if-elif-else, strings, lists, sets, dictionaries


import random
import time
import math


SENTENCES = [
    "Python is a popular programming language",
    "Practice makes a programmer better every day",
    "The quick brown fox jumps over the lazy dog",
    "Computers follow instructions step by step",
    "A loop repeats a block of code many times",
    "Functions help us reuse code without rewriting it",
    "Every bug teaches us something new about our code",
    "Lists and dictionaries store many values together",
]


# ---------- helper functions ----------

def countdown():
    print("Get ready...")
    for number in range(3, 0, -1):
        print(number)
        time.sleep(1)
    print("TYPE!\n")


def clean(text):
    # lower case and no extra spaces, so "Python " and "python" are treated the same
    return text.lower().strip()


def check_accuracy(original, typed):
    # compares the sentences word by word
    # returns the number of correct words and a set of wrong words
    original_words = clean(original).split()
    typed_words = clean(typed).split()

    correct = 0
    wrong_words = set()

    for index in range(len(original_words)):
        if index < len(typed_words) and typed_words[index] == original_words[index]:
            correct += 1
        else:
            wrong_words.add(original_words[index])

    return correct, wrong_words


def calculate_wpm(typed, seconds):
    word_count = len(typed.split())
    minutes = seconds / 60

    if minutes == 0:
        return 0

    return math.floor(word_count / minutes)      # whole number of words per minute


def get_rating(wpm, accuracy):
    if accuracy < 50:
        return "Slow down and focus on accuracy first."
    elif wpm >= 40:
        return "Lightning fingers!"
    elif wpm >= 25:
        return "Great typing!"
    elif wpm >= 15:
        return "Good effort, keep practising."
    else:
        return "Keep going, speed comes with practice."


def run_test(test_number, sentence):
    print(f"========== TEST {test_number} ==========")
    print("Type this sentence exactly and press Enter:\n")
    countdown()
    print(">>> " + sentence)

    start = time.perf_counter()
    typed = input(">>> ")
    end = time.perf_counter()

    seconds = round(end - start, 2)
    wpm = calculate_wpm(typed, seconds)
    correct, wrong_words = check_accuracy(sentence, typed)
    total_words = len(sentence.split())
    accuracy = round(correct / total_words * 100, 1)

    print(f"\nTime taken : {seconds} seconds")
    print(f"Speed      : {wpm} WPM")
    print(f"Accuracy   : {accuracy}% ({correct}/{total_words} words)")
    print(f"Comment    : {get_rating(wpm, accuracy)}\n")

    result = {
        "seconds": seconds,
        "wpm": wpm,
        "accuracy": accuracy,
        "wrong_words": wrong_words,
    }
    return result


def print_report(name, results):
    print("==============================")
    print(f"   REPORT CARD: {name}")
    print("==============================")

    total_wpm = 0
    total_accuracy = 0
    best_wpm = 0
    all_wrong_words = set()

    number = 0
    for result in results:
        number += 1
        print(f"Test {number}: {result['wpm']} WPM, {result['accuracy']}% accuracy, {result['seconds']} s")

        total_wpm += result["wpm"]
        total_accuracy += result["accuracy"]

        if result["wpm"] > best_wpm:
            best_wpm = result["wpm"]

        all_wrong_words = all_wrong_words.union(result["wrong_words"])

    average_wpm = round(total_wpm / len(results), 1)
    average_accuracy = round(total_accuracy / len(results), 1)

    print()
    print(f"Best speed       : {best_wpm} WPM")
    print(f"Average speed    : {average_wpm} WPM")
    print(f"Average accuracy : {average_accuracy}%")
    print(f"Overall comment  : {get_rating(average_wpm, average_accuracy)}")

    if all_wrong_words:
        print("\nWords to practise:")
        for word in sorted(all_wrong_words):
            print(" -", word)
    else:
        print("\nPerfect! No wrong words at all.")


# ---------- main program ----------

def main():
    print("==============================")
    print("      TYPING SPEED TEST")
    print("==============================")

    name = input("Enter your name: ").strip()
    if name == "":
        name = "Typist"

    print(f"\nWelcome, {name}! You will type 3 sentences.\n")
    time.sleep(1)

    chosen_sentences = random.sample(SENTENCES, 3)    # 3 different sentences, no repeats
    results = []

    for number in range(len(chosen_sentences)):
        result = run_test(number + 1, chosen_sentences[number])
        results.append(result)
        time.sleep(1)

    print_report(name, results)


main()


# EXTENSION IDEAS
# 1. Let the user choose the number of sentences (1 to 5).
# 2. Add an "easy" list and a "hard" list of sentences and ask for a level.
# 3. Count punctuation and capital letters too (do not use clean()).
# 4. Store the best scores of several players in a dictionary and show a leaderboard.

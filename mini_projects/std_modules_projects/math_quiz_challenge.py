#nr PROJECT: MATH QUIZ CHALLENGE
# A timed quiz where the computer creates new questions every time.
#
# The program should:
# 1. Create questions of five types: addition, subtraction, multiplication,
#    square roots and powers.
# 2. Use random numbers so the quiz is different every time.
# 3. Shuffle the order of the questions.
# 4. Time every answer. A correct answer within 5 seconds gets a speed bonus.
# 5. Keep score for every question type.
# 6. At the end, show the score, total time and the topics that need practice.
#
# Scoring:
# correct answer         -> 10 points
# correct within 5 secs  -> 5 bonus points
# wrong answer           -> 0 points
#
# Concepts used:
# random  -> randint(), choice(), shuffle()
# time    -> perf_counter(), sleep()
# math    -> sqrt(), pow()
# functions, loops, if-elif-else, lists, tuples, dictionaries, sets, strings


import random
import time
import math


TOPICS = ["addition", "subtraction", "multiplication", "square root", "power"]
SPEED_LIMIT = 5          # seconds


# ---------- question makers ----------
# every function returns a tuple: (question text, correct answer)

def make_addition():
    a = random.randint(10, 99)
    b = random.randint(10, 99)
    return (f"{a} + {b}", a + b)


def make_subtraction():
    a = random.randint(20, 99)
    b = random.randint(1, a)              # b is never bigger than a, so no negative answers
    return (f"{a} - {b}", a - b)


def make_multiplication():
    a = random.randint(2, 12)
    b = random.randint(2, 12)
    return (f"{a} x {b}", a * b)


def make_square_root():
    root = random.randint(2, 15)
    number = root * root                  # a perfect square, so the answer is a whole number
    answer = int(math.sqrt(number))
    return (f"square root of {number}", answer)


def make_power():
    base = random.randint(2, 6)
    exponent = random.choice([2, 3])
    answer = int(math.pow(base, exponent))     # math.pow() gives a float, so convert to int
    return (f"{base} to the power {exponent}", answer)


def make_question(topic):
    if topic == "addition":
        return make_addition()
    elif topic == "subtraction":
        return make_subtraction()
    elif topic == "multiplication":
        return make_multiplication()
    elif topic == "square root":
        return make_square_root()
    else:
        return make_power()


# ---------- helper functions ----------

def get_answer():
    # keeps asking until the user types a whole number
    while True:
        value = input("Your answer: ").strip()
        if value.isdigit():
            return int(value)
        print("Please type a whole number.")


def build_quiz(questions_per_topic):
    # makes a list of topics, e.g. 2 of each, then shuffles it
    quiz_topics = []
    for topic in TOPICS:
        for i in range(questions_per_topic):
            quiz_topics.append(topic)

    random.shuffle(quiz_topics)
    return quiz_topics


def ask_question(number, topic):
    question, correct_answer = make_question(topic)

    print(f"\nQ{number} [{topic}]  What is {question}?")

    start = time.perf_counter()
    answer = get_answer()
    end = time.perf_counter()

    seconds = round(end - start, 1)

    if answer == correct_answer:
        points = 10
        if seconds <= SPEED_LIMIT:
            points += 5
            print(f"Correct and fast! ({seconds}s) +15")
        else:
            print(f"Correct! ({seconds}s) +10")
        is_correct = True
    else:
        points = 0
        print(f"Oops! The answer was {correct_answer}. ({seconds}s)")
        is_correct = False

    return is_correct, points, seconds


def print_report(name, score, total_time, topic_stats, weak_topics, total_questions):
    print("\n================================")
    print(f"     RESULTS FOR {name.upper()}")
    print("================================")

    correct_count = 0
    for topic in TOPICS:
        correct = topic_stats[topic]["correct"]
        asked = topic_stats[topic]["asked"]
        correct_count += correct
        print(f"{topic}: {correct}/{asked}")

    percentage = round(correct_count / total_questions * 100)

    print()
    print(f"Correct answers : {correct_count}/{total_questions} ({percentage}%)")
    print(f"Total score     : {score}")
    print(f"Total time      : {round(total_time, 1)} seconds")
    print(f"Average time    : {round(total_time / total_questions, 1)} seconds per question")

    if percentage == 100:
        print("Badge           : MATH WIZARD")
    elif percentage >= 75:
        print("Badge           : NUMBER NINJA")
    elif percentage >= 50:
        print("Badge           : RISING STAR")
    else:
        print("Badge           : KEEP PRACTISING")

    if weak_topics:
        print("\nTopics to practise:", ", ".join(sorted(weak_topics)))
    else:
        print("\nNo weak topics. Excellent work!")


# ---------- main program ----------

def main():
    print("================================")
    print("      MATH QUIZ CHALLENGE")
    print("================================")

    name = input("Enter your name: ").strip()
    if name == "":
        name = "Student"

    print("\nThere are 5 topics: " + ", ".join(TOPICS))
    print("Choose how many questions you want from each topic.")

    while True:
        choice = input("Questions per topic (1-3): ").strip()
        if choice in ["1", "2", "3"]:
            questions_per_topic = int(choice)
            break
        print("Please type 1, 2 or 3.")

    quiz_topics = build_quiz(questions_per_topic)
    total_questions = len(quiz_topics)

    print(f"\n{total_questions} questions coming up. Answer within {SPEED_LIMIT} seconds for a bonus!")
    for number in range(3, 0, -1):
        print(number)
        time.sleep(1)
    print("START!")

    score = 0
    total_time = 0
    weak_topics = set()

    topic_stats = {}
    for topic in TOPICS:
        topic_stats[topic] = {"asked": 0, "correct": 0}

    number = 0
    for topic in quiz_topics:
        number += 1
        is_correct, points, seconds = ask_question(number, topic)

        score += points
        total_time += seconds
        topic_stats[topic]["asked"] += 1

        if is_correct:
            topic_stats[topic]["correct"] += 1
        else:
            weak_topics.add(topic)

    print_report(name, score, total_time, topic_stats, weak_topics, total_questions)


main()


# EXTENSION IDEAS
# 1. Add a new topic: division (make sure the answer is always a whole number).
# 2. Add a "lives" system: the quiz ends after 3 wrong answers.
# 3. Let the user choose a difficulty that changes the range of random numbers.
# 4. Add a question type that uses math.ceil() or math.floor().

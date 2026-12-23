import csv     # makes reading the csv file easy
import random  # needed to pick random questions

# open the csv file and read it
with open("questions.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)  # DictReader uses the header row, so we can use column names
    all_questions = list(reader)   # turn every row into a list item

# pick 5 random questions (sample means no question is picked twice)
questions = random.sample(all_questions, 5)

score = 0  # counts the correct answers

for q in questions:
    # ask the question and make the answer lowercase so "True" and "true" both work
    user_answer = input(q["question"] + " (True/False): ").strip().lower()

    # get the right answer from the file, also lowercase so we can compare them
    correct = q["correct_answer"].strip().lower()
    # check if the user got it right
    if user_answer == correct:
        print("Correct!\n")
        score += 1  # add one point
    else:
        print("Wrong!\n")

# show the final score in the format the task asks for
print("SCORE " + str(score) + "/5")
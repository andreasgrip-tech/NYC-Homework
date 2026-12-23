# True/False Quiz

## Purpose
This is a small command-line quiz written in Python. It reads True/False
questions from a CSV file, picks 5 of them at random, asks the user each
one, and shows the final score at the end in the form `SCORE 3/5`.

## Files
- `quiz.py`: the quiz program
- `questions.csv`: the questions (columns: `id`, `question`, `correct_answer`)

Both files must be in the same folder.

## How to run
1. Open a terminal in the folder that contains both files.
2. Run: `python3 quiz.py`
3. Answer each question, then press Enter.

## How to answer
You must type the **full word**: `true` or `false`.
Upper or lower case does not matter (`True`, `TRUE` and `true` all work),
but shortened answers like `t` or `f` are counted as wrong.
This keeps the code simple: the program just compares what you typed
with the correct answer stored in the file.

## How it works
1. The program reads every row of `questions.csv` into a list.
2. `random.sample` picks 5 different questions, so none repeat.
3. For each question it compares the user's answer with the correct one.
4. A correct answer adds 1 point to the score.
5. At the end it prints the score, for example `SCORE 4/5`.

## AI Use
AI was lightly used during coding to help with unforeseen error messages. Also to help with some difficult parts I got help from Youtube.
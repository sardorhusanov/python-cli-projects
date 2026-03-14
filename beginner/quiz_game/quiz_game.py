from termcolor import  cprint
import random


QUESTION = "question"
OPTIONS = "options"
ANSWER = "answer"

def ask_question(index, question_text, options):
        print(f"Question {index}: {question_text}")

        for option in options:
            print(option)

        return input("Your answer: ").upper().strip()

def run_quiz(quiz):
    random.shuffle(quiz)

    score = 0

    for index, item in enumerate(quiz, 1):
        answer = ask_question(index,item[QUESTION],item[OPTIONS])
        if answer == item[ANSWER]:
            cprint("Correct answer!", "green")
            score += 1
        else:
            cprint(f"Wrong! Correct answer is {item[ANSWER]}", "red")

    print(f"\nQuiz over! Final score is {score} out of {len(quiz)}")
 
def main():
    quiz = [
        {
            QUESTION: "What is the capital of France?",
            OPTIONS: ["A. Paris", "B. London", "C. Berlin", "D. Rome"],
            ANSWER: "A" 
        },
        {
            QUESTION: "Which planet is known as the Red Planet?",
            OPTIONS: ["A. Earth", "B. Mars", "C. Jupiter", "D. Venus"],
            ANSWER: "B"
        },
        {
            QUESTION: "How many days are there in a week?",
            OPTIONS: ["A. 5", "B. 6", "C. 7", "D. 8"],
            ANSWER: "C"
        }
    ]
    run_quiz(quiz)

if __name__ == "__main__":
     main()
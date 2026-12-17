print("What is your name?:")
username = input()
from backend import (
    ask_questions, # This will load up the questions
    check_the_answers, # This will check the answers
    give_feedback, # This will give the feedback after each answer
    total_score # This will give the user the final mark
)

def main():
    outcome = [] # This will store and keep track if answers are correct or not
    for quiz, well_done in ask_questions():

        answer = input(quiz + "")

        correct = check_the_answers(answer, well_done)

        outcome.append(correct)

        print(give_feedback(correct))
    score = total_score(outcome)

    print(f"{username} your final score is {score}/5.") # This will print the final score


if __name__ == "__main__":
    main()
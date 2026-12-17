# This will define where to get the questions from
def ask_questions():
    return [
        #these are the questions to be asked
        ("Can you answer 5 + 5?", "10"),
        ("Do you know what 10 * 10 is?", "100"),
        ("What is 8 - 2?", "6"),
        ("Can you tell what 25 * 25 is?", "625"),
        ("What is the answer to the Great Question of Life, the Universe and Everything?", "42")
    ]

# This code will check the answers given
def check_the_answers(answer, well_done):
    return answer == well_done

# This code will give feedback for the answers given
def give_feedback(correct_answer):
        if correct_answer:
            return "Well Done You Got It Right!"
        return "You Are Wrong, Hard Luck!"

# This code will calculate the scores from the quize
def total_score(outcome):
    return sum(outcome)
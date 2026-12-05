"""
Program Name: Hogwarts O.W.L.s Trivia Quiz
Description: An interactive, text-based Harry Potter multiple-choice trivia
             game that validates user input, tracks the player's score, and
             awards an official Hogwarts O.W.L. grade at the end.
Author: Brittney Grover
Date Created: November 28, 2026

Citations:
- Harry Potter trivia facts are based on J.K. Rowling's Harry Potter series.
- Code structure and brainstorming assisted by Gemini AI (Google).
"""

import random


def display_intro():
    """Display the welcome banner and instructions for the player."""
    print("=" * 55)
    print("   WELCOME TO THE HOGWARTS O.W.L.s TRIVIA QUIZ!")
    print("=" * 55)
    print("Test your wizarding knowledge to earn your O.W.L. grade.")
    print("Instructions: Type A, B, C, or D and press Enter.\n")


def ask_question(question_data):
    """
    Display a single trivia question, validate the player's answer,
    and return True if correct or False if incorrect.
    """
    print(question_data["question"])
    for option in question_data["options"]:
        print(f"  {option}")

    valid_choices = ["A", "B", "C", "D"]

    # Input validation loop to prevent errors from invalid entries
    while True:
        answer = input("Your answer (A, B, C, or D): ").strip().upper()
        if answer in valid_choices:
            break
        print("Invalid input! Please enter only A, B, C, or D.")

    if answer == question_data["answer"]:
        print("Correct! 10 points to your house!\n")
        return True
    else:
        print(f"Incorrect! The correct answer was {question_data['answer']}.\n")
        return False


def calculate_owl_grade(score, total):
    """
    Calculate the player's percentage score and return the
    corresponding Hogwarts O.W.L. grade.
    """
    percentage = (score / total) * 100

    if percentage >= 90:
        return "O - Outstanding"
    elif percentage >= 80:
        return "E - Exceeds Expectations"
    elif percentage >= 70:
        return "A - Acceptable"
    elif percentage >= 50:
        return "P - Poor"
    else:
        return "T - Troll"


def main():
    """Run the main quiz loop, track scores, and handle replay prompts."""
    questions = [
        {
            "question": "1. What is the name of the three-headed dog guarding the Philosopher's Stone?",
            "options": ["A) Fang", "B) Fluffy", "C) Norbert", "D) Buckbeak"],
            "answer": "B"
        },
        {
            "question": "2. Which spell is used to disarm an opponent?",
            "options": ["A) Expelliarmus", "B) Stupefy", "C) Lumos", "D) Alohomora"],
            "answer": "A"
        },
        {
            "question": "3. What form does Harry Potter's Patronus take?",
            "options": ["A) Phoenix", "B) Otter", "C) Stag", "D) Wolf"],
            "answer": "C"
        },
        {
            "question": "4. Who is the ghost of Gryffindor Tower?",
            "options": ["A) The Bloody Baron", "B) The Grey Lady", "C) The Fat Friar", "D) Nearly Headless Nick"],
            "answer": "D"
        },
        {
            "question": "5. What position does Harry play on the Gryffindor Quidditch team?",
            "options": ["A) Chaser", "B) Beater", "C) Keeper", "D) Seeker"],
            "answer": "D"
        },
        {
            "question": "6. Which Hogwarts house values hard work, patience, and loyalty?",
            "options": ["A) Hufflepuff", "B) Ravenclaw", "C) Gryffindor", "D) Slytherin"],
            "answer": "A"
        }
    ]

    display_intro()

    while True:
        score = 0
        # Shuffle a copy of the questions so each playthrough is different
        quiz_order = questions.copy()
        random.shuffle(quiz_order)

        for q in quiz_order:
            if ask_question(q):
                score += 1

        total = len(quiz_order)
        owl_grade = calculate_owl_grade(score, total)

        print("=" * 55)
        print(f"Quiz Complete! Final Score: {score}/{total}")
        print(f"Your O.W.L. Grade: {owl_grade}")
        print("=" * 55)

        # Validate the replay prompt
        while True:
            replay = input("\nWould you like to play again? (Y/N): ").strip().upper()
            if replay in ["Y", "N"]:
                break
            print("Please enter Y for Yes or N for No.")

        if replay == "N":
            print("\nMischief Managed! Thanks for playing.")
            break
        print("\nStarting a new round...\n")


if __name__ == "__main__":
    main()

"""
Hogwarts O.W.L.s Trivia Quiz
Author: Brittney Grover
Course: CS 161P
Description: An interactive Harry Potter-themed multiple-choice trivia quiz
that shuffles questions, validates user input, tracks score, and assigns an
official O.W.L. grade.
"""

import random

QUESTIONS = [
    {
        "question": "Which spell is used to disarm an opponent?",
        "options": ["A) Stupefy", "B) Expelliarmus", "C) Alohomora", "D) Petrificus Totalus"],
        "answer": "B",
    },
    {
        "question": "What is the name of the three-headed dog guarding the trapdoor?",
        "options": ["A) Fang", "B) Norbert", "C) Fluffy", "D) Aragog"],
        "answer": "C",
    },
    {
        "question": "Which potion is also known as 'Liquid Luck'?",
        "options": ["A) Felix Felicis", "B) Polyjuice Potion", "C) Amortentia", "D) Veritaserum"],
        "answer": "A",
    },
    {
        "question": "Who was the Hogwarts Headmaster before Albus Dumbledore?",
        "options": ["A) Phineas Nigellus Black", "B) Horace Slughorn", "C) Severus Snape", "D) Armando Dippet"],
        "answer": "D",
    },
    {
        "question": "What form does Harry Potter's Patronus take?",
        "options": ["A) An otter", "B) A stag", "C) A phoenix", "D) A doe"],
        "answer": "B",
    },
    {
        "question": "What is the core of Harry Potter's wand?",
        "options": ["A) Dragon heartstring", "B) Unicorn hair", "C) Phoenix feather", "D) Veela hair"],
        "answer": "C",
    },
    {
        "question": "In Quidditch, how many points is catching the Golden Snitch worth?",
        "options": ["A) 50 points", "B) 100 points", "C) 120 points", "D) 150 points"],
        "answer": "D",
    },
    {
        "question": "What is the name of the wizarding bank in Diagon Alley?",
        "options": ["A) Gringotts", "B) Ollivanders", "C) Flourish and Blotts", "D) Zonko's"],
        "answer": "A",
    },
    {
        "question": "Which magical creature can only be seen by someone who has witnessed death?",
        "options": ["A) Hippogriff", "B) Thestral", "C) Niffler", "D) Bowtruckle"],
        "answer": "B",
    },
    {
        "question": "What does the acronym O.W.L. stand for?",
        "options": [
            "A) Official Wizard License",
            "B) Order of Wizardry Learning",
            "C) Ordinary Wizarding Level",
            "D) Optimal Wand Logic",
        ],
        "answer": "C",
    },
]


def display_instructions():
    """Display the quiz welcome banner and instructions."""
    print("=" * 55)
    print("       WELCOME TO THE HOGWARTS O.W.L.s TRIVIA QUIZ")
    print("=" * 55)
    print("Answer each multiple-choice question by typing A, B, C, or D.")
    print("At the end, you will receive your official O.W.L. grade!\n")


def ask_question(number, total, item):
    """Display one question with dynamic numbering, validate A-D input, and return True if correct."""
    print(f"Question {number} of {total}: {item['question']}")
    for option in item["options"]:
        print(f"  {option}")

    while True:
        guess = input("Your answer (A, B, C, or D): ").strip().upper()
        if guess in ("A", "B", "C", "D"):
            break
        print("Invalid input! Please enter A, B, C, or D.")

    if guess == item["answer"]:
        print("Correct! Ten points to your house!\n")
        return True
    else:
        print(f"Incorrect. The correct answer was {item['answer']}.\n")
        return False


def calculate_owl_grade(score, total):
    """Return the official O.W.L. grade and message based on percentage."""
    percent = (score / total) * 100

    if percent >= 90:
        return "O (Outstanding)", "Brilliant work! Professor McGonagall is impressed."
    elif percent >= 80:
        return "E (Exceeds Expectations)", "Great job! You're ready for N.E.W.T.-level classes."
    elif percent >= 70:
        return "A (Acceptable)", "You passed your O.W.L.s!"
    elif percent >= 60:
        return "P (Poor)", "So close—spend a bit more time in the Hogwarts library."
    elif percent >= 40:
        return "D (Dreadful)", "You'll need to review your notes before retaking the exam."
    else:
        return "T (Troll)", "Better luck next term—even Fred and George did better!"


def ask_replay():
    """Ask the user if they want to play again with input validation."""
    while True:
        choice = input("Would you like to retake your O.W.L.s? (Y/N): ").strip().upper()
        if choice in ("Y", "YES"):
            return True
        elif choice in ("N", "NO"):
            return False
        print("Invalid input! Please enter Y or N.")


def main():
    """Run the main game loop for the Hogwarts O.W.L.s Trivia Quiz."""
    display_instructions()

    while True:
        quiz_questions = QUESTIONS.copy()
        random.shuffle(quiz_questions)

        score = 0
        total = len(quiz_questions)

        # Dynamically number each question 1..total after shuffling
        for number, item in enumerate(quiz_questions, start=1):
            if ask_question(number, total, item):
                score += 1

        grade, message = calculate_owl_grade(score, total)
        print("=" * 55)
        print(f"Final Score: {score}/{total} ({(score / total) * 100:.0f}%)")
        print(f"O.W.L. Grade: {grade}")
        print(message)
        print("=" * 55 + "\n")

        if not ask_replay():
            print("Mischief managed! Thanks for playing.")
            break
        print("\nShuffling questions for a new exam...\n")


if __name__ == "__main__":
    main()

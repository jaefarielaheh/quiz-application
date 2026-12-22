from quiz import Quiz


quiz = Quiz()

quiz.add_question(
    "Which language is used for AI development?",
    {
        "A": "HTML",
        "B": "Python",
        "C": "CSS",
        "D": "SQL"
    },
    "B"
)

quiz.add_question(
    "What does OOP stand for?",
    {
        "A": "Object-Oriented Programming",
        "B": "Online Operating Program",
        "C": "Open Object Process",
        "D": "Object Operation Process"
    },
    "A"
)

quiz.add_question(
    "Which data type stores key-value pairs?",
    {
        "A": "List",
        "B": "Tuple",
        "C": "Dictionary",
        "D": "Set"
    },
    "C"
)

quiz.add_question(
    "Which keyword defines a function in Python?",
    {
        "A": "class",
        "B": "def",
        "C": "return",
        "D": "import"
    },
    "B"
)

quiz.add_question(
    "Which method adds an item to a list?",
    {
        "A": "remove()",
        "B": "delete()",
        "C": "append()",
        "D": "clear()"
    },
    "C"
)


while True:
    print("\n========== QUIZ APPLICATION ==========")
    print("1. Start Quiz")
    print("2. Show All Questions")
    print("3. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        quiz.start_quiz()

    elif choice == "2":
        quiz.display_all_questions()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option! Please try again.")
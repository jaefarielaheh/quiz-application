from question import Question


class Quiz:
    def __init__(self):
        self.questions = []
        self.score = 0

    def add_question(self, question_text, options, correct_answer):
        question = Question(
            question_text,
            options,
            correct_answer
        )

        self.questions.append(question)

    def display_all_questions(self):
        if not self.questions:
            print("No questions available!")
            return

        for index, question in enumerate(self.questions, start=1):
            print(f"\nQuestion {index}:")
            question.display_question()

    def start_quiz(self):
        if not self.questions:
            print("No questions available!")
            return

        self.score = 0

        print("\n========== QUIZ STARTED ==========")

        for index, question in enumerate(self.questions, start=1):
            print(f"\nQuestion {index} of {len(self.questions)}")

            question.display_question()

            answer = input("Your answer (A/B/C/D): ").strip().upper()

            while answer not in ["A", "B", "C", "D"]:
                print("Invalid answer! Choose A, B, C or D.")
                answer = input("Your answer: ").strip().upper()

            if question.check_answer(answer):
                print("Correct answer!")
                self.score += 1
            else:
                print("Wrong answer!")
                print("Correct answer:", question.correct_answer)

        self.show_result()

    def show_result(self):
        total = len(self.questions)

        percentage = (self.score / total) * 100

        print("\n========== QUIZ RESULT ==========")
        print("Total Questions:", total)
        print("Correct Answers:", self.score)
        print("Wrong Answers:", total - self.score)
        print("Final Score:", f"{percentage:.1f}%")
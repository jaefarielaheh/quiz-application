class Question:
    def __init__(self, question_text, options, correct_answer):
        self.question_text = question_text
        self.options = options
        self.correct_answer = correct_answer

    def display_question(self):
        print("\n" + self.question_text)

        for option, text in self.options.items():
            print(f"{option}. {text}")

    def check_answer(self, answer):
        return answer.upper() == self.correct_answer.upper()
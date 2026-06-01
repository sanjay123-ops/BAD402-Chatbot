import random

quiz_questions = [
    {
        "question": "Who invented Python?",
        "answer": "guido van rossum"
    },
    {
        "question": "Capital of India?",
        "answer": "new delhi"
    }
]


def get_quiz_question():
    return random.choice(quiz_questions)
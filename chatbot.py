from entertainment import (
    get_joke,
    get_quote,
    get_fact,
    get_riddle
)

from quiz import get_quiz_question

from mood_detector import detect_mood


from game import play_rps, guess_number

from datetime import datetime


current_riddle = None
current_question = None


def get_bot_response(user_input):

    global current_question
    global current_riddle

    user_input = user_input.lower()


    mood_response = detect_mood(user_input)

    if mood_response:
        return mood_response


    greetings = [
        "hello",
        "hi",
        "hey",
        "good morning",
        "good evening"
    ]


    if any(word in user_input for word in greetings):

        return (
            "Hello! I am FunFusion AI PRO.\n"
            "I can entertain you, motivate you, "
            "give quizzes, riddles, games, study help and more."
        )


    elif "joke" in user_input:

        return get_joke()


    elif "quote" in user_input or "motivate" in user_input:

        return get_quote()


    elif "fact" in user_input:

        return get_fact()

    elif "quiz" in user_input:

        current_question = get_quiz_question()

        return (
            "Quiz Time!\n\n"
            + current_question["question"]
        )


    elif "riddle" in user_input:

        current_riddle = get_riddle()

        return (
            "Riddle Time!\n\n"
            + current_riddle["question"]
        )


    elif current_question is not None:

        if user_input == current_question["answer"]:

            current_question = None

            return (
                "Correct Answer!\n"
                "Excellent work."
            )

        else:

            answer = current_question["answer"]

            current_question = None

            return (
                f"Wrong Answer.\n"
                f"Correct answer is: {answer}"
            )


    elif current_riddle is not None:

        if user_input == current_riddle["answer"]:

            current_riddle = None

            return (
                "Correct!\n"
                "Nice thinking."
            )

        else:

            answer = current_riddle["answer"]

            current_riddle = None

            return (
                f"Wrong.\n"
                f"The correct answer is: {answer}"
            )


    elif "game" in user_input:

        return (
            "Available Games:\n\n"
            "1. Rock Paper Scissors\n"
            "Type:\n"
            "- rock\n"
            "- paper\n"
            "- scissors\n\n"
            "2. Number Guessing Game\n"
            "Type:\n"
            "- guess 5"
        )


    elif user_input in ["rock", "paper", "scissors"]:

        return play_rps(user_input)


    elif "guess" in user_input:

        try:

            number = int(user_input.split()[1])

            return guess_number(number)

        except:

            return "Use format: guess 5"


    elif "productivity" in user_input:

        return (
            "Tips for better productivity:\n"
            "1. Avoid multitasking\n"
            "2. Use Pomodoro technique\n"
            "3. Keep your phone away while studying"
        )


    elif "what is ai" in user_input:

        return (
            "Artificial Intelligence is the simulation "
            "of human intelligence by machines."
        )


    elif "machine learning" in user_input:

        return (
            "Machine Learning is a subset of AI "
            "that allows systems to learn from data."
        )


    elif "deep learning" in user_input:

        return (
            "Deep Learning uses neural networks "
            "with multiple layers for learning."
        )


    elif "bored" in user_input:

        return (
            "Let's do something fun!\n\n"
            "Try:\n"
            "- joke\n"
            "- riddle\n"
            "- quiz\n"
            "- game\n"
            "- fact"
        )


    elif "who are you" in user_input:

        return (
            "I am FunFusion AI PRO,\n"
            "an advanced multi-purpose AI assistant "
            "developed using Python."
        )


    elif "time" in user_input:

        current_time = datetime.now().strftime("%I:%M %p")

        return f"Current time is {current_time}"


    elif "date" in user_input:

        current_date = datetime.now().strftime("%d-%m-%Y")

        return f"Today's date is {current_date}"


    elif "bye" in user_input:

        return (
            "Goodbye!\n"
            "Have an amazing day."
        )


    else:

        return (
            "I didn't fully understand that.\n\n"
            "You can ask for:\n"
            "- jokes\n"
            "- quotes\n"
            "- facts\n"
            "- riddles\n"
            "- quiz\n"
            "- games\n"
            "- study tips\n"
            "- AI concepts"
        )
import random


jokes = [

    "Why do programmers prefer dark mode? Because light attracts bugs.",

    "Why did the Python developer wear glasses? Because he couldn't C.",

    "Why was the computer cold? It forgot to close Windows.",

    "Why do Java developers wear glasses? Because they don't C#.",

    "Why was the math teacher suspicious? Too many problems.",

    "Why did the AI chatbot go to school? To improve its neural network.",

    "Debugging: Being the detective in a crime movie where you are also the murderer.",

    "Why did the smartphone need glasses? It lost all its contacts.",

    "Why don’t robots panic? They have nerves of steel.",

    "I told my laptop I needed a break. Now it won't stop updating."
]


quotes = [

    "Success doesn't come from motivation. It comes from discipline.",

    "Dream big. Start small. Act now.",

    "Consistency beats talent when talent doesn't work hard.",

    "Your future is created by what you do today.",

    "The expert in anything was once a beginner.",

    "Do something today that your future self will thank you for.",

    "Small progress is still progress.",

    "Focus on improving yourself, not proving yourself."
]


facts = [

    "An octopus has three hearts and blue blood.",

    "Honey never spoils and can last thousands of years.",

    "Bananas are technically berries.",

    "Sharks existed before trees.",

    "The Eiffel Tower grows taller during summer.",

    "The human brain contains around 86 billion neurons.",

    "Python programming language was named after Monty Python."
]


riddles = [

    {
        "question": "What has hands but cannot clap?",
        "answer": "clock"
    },

    {
        "question": "What comes once in a minute, twice in a moment, but never in a thousand years?",
        "answer": "m"
    },

    {
        "question": "The more you take, the more you leave behind. What are they?",
        "answer": "footsteps"
    }
]


def get_joke():
    return random.choice(jokes)


def get_quote():
    return random.choice(quotes)


def get_fact():
    return random.choice(facts)


def get_riddle():
    return random.choice(riddles)
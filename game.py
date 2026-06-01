import random


# ---------------- ROCK PAPER SCISSORS ----------------

choices = ["rock", "paper", "scissors"]


def play_rps(user_choice):

    bot_choice = random.choice(choices)

    if user_choice == bot_choice:

        return (
            f"I chose {bot_choice}.\n"
            "It's a tie!"
        )

    elif (
        (user_choice == "rock" and bot_choice == "scissors")
        or
        (user_choice == "paper" and bot_choice == "rock")
        or
        (user_choice == "scissors" and bot_choice == "paper")
    ):

        return (
            f"I chose {bot_choice}.\n"
            "You win!"
        )

    else:

        return (
            f"I chose {bot_choice}.\n"
            "I win!"
        )


# ---------------- NUMBER GUESSING ----------------

secret_number = random.randint(1, 10)


def guess_number(user_guess):

    global secret_number

    if user_guess == secret_number:

        secret_number = random.randint(1, 100)

        return (
            "Correct!\n"
            "You guessed the number."
        )

    elif user_guess < secret_number:

        return "Too low! Try again."

    else:

        return "Too high! Try again."
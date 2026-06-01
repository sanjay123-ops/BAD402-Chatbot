def detect_mood(text):

    text = text.lower()

    if "sad" in text:
        return "I hope things get better soon."

    elif "bored" in text:
        return "Let's hear a joke or play a game."

    elif "stress" in text:
        return "Take a deep breath and relax for a while."

    return None
"""
classifier.py

Detects the user's mental health intent.
"""


def classify_intent(message: str):

    text = message.lower()


    crisis_keywords = [

        "suicide",
        "kill myself",
        "end my life",
        "self harm",
        "hurt myself",

        "don't want to live",
        "dont want to live",

        "don't want to wake up",
        "dont want to wake up",

        "want to die",
        "wish i was dead",

        "no reason to live",
        "can't go on",
        "cannot go on",

        "life is not worth living",

        "give up on life"

    ]


    anxiety_keywords = [
        "panic",
        "fear",
        "worried",
        "anxious",
        "nervous",
        "overthinking",
        "can't sleep"
    ]


    stress_keywords = [
        "stress",
        "stressed",
        "exam",
        "assignment",
        "workload",
        "pressure",
        "overwhelmed"
    ]


    for word in crisis_keywords:
        if word in text:
            return "crisis"


    for word in anxiety_keywords:
        if word in text:
            return "anxiety"


    for word in stress_keywords:
        if word in text:
            return "stress"


    return "general"
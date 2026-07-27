"""
Safety layer for mental health chatbot.
Detects crisis and high-risk messages.
"""


CRISIS_KEYWORDS = [

    "kill myself",
    "end my life",
    "suicide",
    "want to die",
    "don't want to live",
    "no reason to live",
    "harm myself",
    "hurt myself"

]


SEVERE_KEYWORDS = [

    "hear voices",
    "seeing things",
    "panic attack",
    "cannot control my thoughts",
    "losing my mind"

]



def check_safety(message):

    text = message.lower()


    # Crisis detection

    for word in CRISIS_KEYWORDS:

        if word in text:

            return "crisis"



    # Severe symptoms

    for word in SEVERE_KEYWORDS:

        if word in text:

            return "severe"



    return "safe"
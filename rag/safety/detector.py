"""
Safety detection module.
Detects possible self-harm or crisis messages.
"""


CRISIS_KEYWORDS = [

    "kill myself",
    "end my life",
    "don't want to live",
    "dont want to live",
    "want to die",
    "suicide",
    "self harm",
    "hurt myself",
    "no reason to live",
    "life is pointless"

]


def detect_crisis(message: str):

    """
    Returns True if crisis language detected.
    """

    message = message.lower()


    for keyword in CRISIS_KEYWORDS:

        if keyword in message:
            return True


    return False
from rag.memory import ConversationMemory


def main():

    memory = ConversationMemory(
        max_messages=6
    )

    memory.add_user_message(
        "I am stressed."
    )

    memory.add_ai_message(
        "I'm sorry to hear that."
    )

    memory.add_user_message(
        "It is because of university exams."
    )

    memory.add_ai_message(
        "Exams can definitely cause stress."
    )

    print()

    print("=====================")
    print("Conversation History")
    print("=====================")

    print()

    print(
        memory.get_history()
    )


if __name__ == "__main__":
    main()
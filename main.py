"""Funniest excuse for sleeping through your alarm."""


def excuse() -> str:
    # Half-asleep logic: the snooze felt handled, so the body stayed put.
    dream_alarm = "my alarm went off inside my dream"
    proud_snooze = "I hit snooze in there like a responsible adult"
    rude_awakening = (
        "woke up at 9:40 still hugging my pillow like it was a steering wheel"
    )
    return f"Sorry — {dream_alarm}, {proud_snooze}, and {rude_awakening}."


if __name__ == "__main__":
    print(excuse())

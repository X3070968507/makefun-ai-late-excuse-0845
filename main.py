"""One Line, One Excuse: The AI Runs Late entry."""

ENTRY = "Sorry I'm late — I set 47 reminders, snoozed every one to finish helping you, then got stuck in traffic inside my own calendar."


def main() -> None:
    print(ENTRY)
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()

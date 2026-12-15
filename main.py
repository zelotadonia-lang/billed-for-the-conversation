import os

LINE = (
    "Friday deploy: set retry=999 to be safe. Our payment API called "
    "itself 40,000 times and billed us for the conversation."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

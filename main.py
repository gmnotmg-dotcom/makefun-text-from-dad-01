import os

LINE = (
    "K. Check your oil. Your mother says eat something. "
    "I was not asleep, I was resting my eyes, which is why "
    "this reply took three hours. - Dad"
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

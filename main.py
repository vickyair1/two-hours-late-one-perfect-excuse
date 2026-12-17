import os

MESSAGE = (
    "Boss, sorry, just woke up two hours late. "
    "I dreamed you promoted me for punctuality and stayed to accept it. "
    "Sprinting now."
)


def main():
    assert 1 <= len(MESSAGE) <= 180
    assert len(MESSAGE.split()) < 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()

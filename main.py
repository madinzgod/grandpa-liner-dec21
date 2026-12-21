import os

LINE = (
    "Hi honey, I asked Alexa to call you. She ordered cat food. "
    "We don't have a cat. Anyway, call Grandpa."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

import os

LINE = (
    "Hi honey, I joined the gym. The trainer asked my goals. "
    "I said: get up from this chair without sound effects. Love, Grandpa"
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

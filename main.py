import os

LINE = (
    "Sweetheart, I finally beat Grandma at Scrabble. She says 'qi' isn't "
    "a word. The dictionary and I are sleeping on the couch. Love, Grandpa"
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

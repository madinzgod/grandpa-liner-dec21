import os

LINE = (
    "HAPPY BIRTHDAY SWEETHEART. Sorry for shouting, caps lock is stuck, "
    "and so is the garage door. Your present is in there. "
    "Bring WD-40. Love, Grandpa"
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

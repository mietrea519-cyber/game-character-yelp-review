import os

LINE = (
    "★☆☆☆☆ I, his sworn knight, died with 99 healing potions untouched — "
    "he was 'saving them for a harder boss.' Sir, this boss is digesting me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

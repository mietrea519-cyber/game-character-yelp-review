import os

LINE = (
    "★☆☆☆☆ Fourteen deaths in the same spike pit, and he still sprints in "
    "like the spikes owe him money. I am the one full of holes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

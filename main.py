"""Write the coffee machine's Monday excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm slow — it's Monday, I need coffee before I can make "
    "coffee, and you keep drinking all my motivation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

"""Fridge light, 3 a.m.: one line, spoken by the light itself."""

import os

LINE = (
    "3 a.m.: you're eating your sister's tiramisu from the tin, mumbling "
    "'it'll spoil by morning,' blaming the cat at breakfast. "
    "The cat learned that look from you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

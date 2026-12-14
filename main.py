"""Write one single-sentence excuse for being late."""

import os

EXCUSE = (
    "Sorry I'm late — my houseplant filed a noise complaint against "
    "my alarm clock, and I had to stay for the mediation."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

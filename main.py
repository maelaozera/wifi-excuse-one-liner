"""Write a one-line Wi-Fi excuse, in the router's own voice."""

import os

ENTRY = (
    "I didn't drop your call — I blinked my little green light, "
    "saw 47 devices and your neighbour's microwave, and chose peace."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

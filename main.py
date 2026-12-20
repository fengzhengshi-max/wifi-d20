"""Write a single comic contingency plan for a total Wi-Fi outage."""

import os

ENTRY = (
    "If the Wi-Fi dies for good, I will dust off a board game, "
    "declare the router a modern-art sculpture, and teach the "
    "houseplants Morse code until somebody blinks first at charades."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, "entry must fit the 1-240 character gate"
    assert ENTRY.endswith("."), "entry should be one finished sentence"
    assert "http" not in ENTRY.lower(), "entry must not contain links"
    assert "\n" not in ENTRY, "entry must stay on one line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

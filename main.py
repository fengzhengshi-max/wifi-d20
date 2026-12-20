import os

LINE = (
    "When the Wi-Fi dies completely, I will unplug the router for ten "
    "sacred seconds, plug it back in, and if that fails, gather the "
    "family around its blinking red light like a campfire and "
    "introduce everyone by name."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240
    assert LINE.endswith(".") and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

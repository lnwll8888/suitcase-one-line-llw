"""Three Chargers, One Hoodie: one line from a suitcase after the trip."""

LINE = (
    "Three chargers, one hoodie, and souvenirs for people you barely like "
    "\u2014 I carried it all, and still got left by the door for a week."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()

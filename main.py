import os

LINE = "★★☆☆☆ Third packet this week, boiled at 2:07 a.m., eaten straight from the pot over a spreadsheet due at nine. Would not recommend this human. See him Thursday."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

import os

LINE = (
    "You ignored my low-toner warning for six months, so I ate page 2 of "
    "your boarding pass at 5:40 a.m. — consider us even."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

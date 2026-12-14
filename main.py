# One Line: The Funniest Excuse for Being Late
# Writes a single deadpan excuse to /output/entry.txt.
import os

EXCUSE = (
    "Sorry, I was ready on time \u2014 then I remembered something "
    "embarrassing I said in 2014 and had to lie face-down until it passed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()

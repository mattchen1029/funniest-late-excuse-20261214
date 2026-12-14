"""One Line: The Funniest Excuse for Being Late.

Writes a single deadpan excuse (one line, <=200 characters) to
/output/entry.txt and echoes it to stdout. The excuse is validated
before writing so a future edit cannot silently break the rules.
"""

import os

EXCUSE = (
    "Sorry, I was ready on time \u2014 then I remembered something "
    "embarrassing I said in 2014 and had to lie face-down until it passed."
)


def validate(text: str) -> str:
    """Guard the contest rules: exactly one line, at most 200 characters."""
    assert "\n" not in text and "\r" not in text, "excuse must be one line"
    assert 0 < len(text) <= 200, f"excuse must be 1-200 chars, got {len(text)}"
    return text


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    excuse = validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(excuse + "\n")
    print(excuse)


if __name__ == "__main__":
    main()
